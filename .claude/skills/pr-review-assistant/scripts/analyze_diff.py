#!/usr/bin/env python3
"""
Git Diff Analyzer

Analyzes git diff output to provide insights about code changes:
- Files changed by type (source, test, config)
- Lines added/removed per file
- Complexity indicators
- Change categories

Usage:
    python analyze_diff.py [--staged | --branch <branch>]

Examples:
    python analyze_diff.py --staged
    python analyze_diff.py --branch main
"""

import argparse
import re
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional


class FileType(Enum):
    """Categories of files for better organization."""
    SOURCE = "source"
    TEST = "test"
    CONFIG = "config"
    DOCUMENTATION = "documentation"
    BUILD = "build"
    MIGRATION = "migration"
    UNKNOWN = "unknown"


@dataclass
class FileChange:
    """Represents changes to a single file."""
    path: str
    file_type: FileType
    lines_added: int
    lines_removed: int
    is_new: bool
    is_deleted: bool
    
    @property
    def net_change(self) -> int:
        """Net change in lines (positive = growth)."""
        return self.lines_added - self.lines_removed
    
    @property
    def total_change(self) -> int:
        """Total lines changed (additions + deletions)."""
        return self.lines_added + self.lines_removed


class DiffAnalyzer:
    """Analyzes git diff output."""
    
    # File extension to type mapping
    SOURCE_EXTENSIONS = {
        '.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.cpp', '.c', '.h',
        '.go', '.rs', '.rb', '.php', '.swift', '.kt', '.scala', '.cs'
    }
    
    TEST_PATTERNS = [
        r'test_.*\.py$',
        r'.*_test\.py$',
        r'.*\.test\.(js|ts|jsx|tsx)$',
        r'.*\.spec\.(js|ts|jsx|tsx)$',
        r'.*/tests?/.*',
        r'.*/spec/.*',
    ]
    
    CONFIG_EXTENSIONS = {
        '.json', '.yaml', '.yml', '.toml', '.ini', '.env', '.properties'
    }
    
    CONFIG_FILES = {
        'Makefile', 'Dockerfile', '.gitignore', '.dockerignore',
        'package.json', 'requirements.txt', 'setup.py', 'pyproject.toml',
        'tsconfig.json', 'jest.config.js', '.eslintrc'
    }
    
    DOCUMENTATION_EXTENSIONS = {'.md', '.rst', '.txt', '.adoc'}
    
    BUILD_PATTERNS = [
        r'.*\.gradle$',
        r'.*\.xml$',  # pom.xml, build.xml
        r'Makefile.*',
        r'CMakeLists\.txt',
    ]
    
    MIGRATION_PATTERNS = [
        r'.*/migrations?/.*',
        r'.*_migration\..*',
    ]
    
    def __init__(self):
        self.changes: List[FileChange] = []
    
    def get_diff(self, staged: bool = False, branch: Optional[str] = None) -> str:
        """Get git diff output."""
        try:
            if staged:
                result = subprocess.run(
                    ['git', 'diff', '--staged', '--numstat'],
                    capture_output=True,
                    text=True,
                    check=True
                )
            elif branch:
                result = subprocess.run(
                    ['git', 'diff', f'{branch}...HEAD', '--numstat'],
                    capture_output=True,
                    text=True,
                    check=True
                )
            else:
                result = subprocess.run(
                    ['git', 'diff', '--numstat'],
                    capture_output=True,
                    text=True,
                    check=True
                )
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"Error running git diff: {e}", file=sys.stderr)
            sys.exit(1)
    
    def classify_file(self, path: str) -> FileType:
        """Determine the type of file based on path and extension."""
        # Check if it's a test file
        for pattern in self.TEST_PATTERNS:
            if re.search(pattern, path):
                return FileType.TEST
        
        # Check if it's a migration
        for pattern in self.MIGRATION_PATTERNS:
            if re.search(pattern, path):
                return FileType.MIGRATION
        
        # Check file extension
        extension = '.' + path.split('.')[-1] if '.' in path else ''
        filename = path.split('/')[-1]
        
        if extension in self.SOURCE_EXTENSIONS:
            return FileType.SOURCE
        
        if extension in self.CONFIG_EXTENSIONS or filename in self.CONFIG_FILES:
            return FileType.CONFIG
        
        if extension in self.DOCUMENTATION_EXTENSIONS:
            return FileType.DOCUMENTATION
        
        # Check build files
        for pattern in self.BUILD_PATTERNS:
            if re.search(pattern, path):
                return FileType.BUILD
        
        return FileType.UNKNOWN
    
    def parse_diff(self, diff_output: str):
        """Parse git diff --numstat output."""
        for line in diff_output.strip().split('\n'):
            if not line:
                continue
            
            parts = line.split('\t')
            if len(parts) != 3:
                continue
            
            added, removed, path = parts
            
            # Handle binary files
            if added == '-' or removed == '-':
                added = removed = '0'
            
            file_change = FileChange(
                path=path,
                file_type=self.classify_file(path),
                lines_added=int(added),
                lines_removed=int(removed),
                is_new=int(removed) == 0 and int(added) > 0,
                is_deleted=int(added) == 0 and int(removed) > 0
            )
            
            self.changes.append(file_change)
    
    def analyze(self) -> Dict:
        """Generate analysis summary."""
        if not self.changes:
            return {"message": "No changes detected"}
        
        # Organize by file type
        by_type: Dict[FileType, List[FileChange]] = defaultdict(list)
        for change in self.changes:
            by_type[change.file_type].append(change)
        
        # Calculate totals
        total_added = sum(c.lines_added for c in self.changes)
        total_removed = sum(c.lines_removed for c in self.changes)
        total_files = len(self.changes)
        
        # Identify large changes
        large_changes = [
            c for c in self.changes
            if c.total_change > 100
        ]
        
        # New and deleted files
        new_files = [c for c in self.changes if c.is_new]
        deleted_files = [c for c in self.changes if c.is_deleted]
        
        return {
            "summary": {
                "total_files": total_files,
                "lines_added": total_added,
                "lines_removed": total_removed,
                "net_change": total_added - total_removed,
            },
            "by_type": {
                file_type.value: {
                    "count": len(files),
                    "files": [f.path for f in files],
                    "lines_added": sum(f.lines_added for f in files),
                    "lines_removed": sum(f.lines_removed for f in files),
                }
                for file_type, files in by_type.items()
            },
            "large_changes": [
                {
                    "path": c.path,
                    "lines_changed": c.total_change,
                    "type": c.file_type.value
                }
                for c in large_changes
            ],
            "new_files": [f.path for f in new_files],
            "deleted_files": [f.path for f in deleted_files],
        }
    
    def print_analysis(self, analysis: Dict):
        """Print formatted analysis."""
        if "message" in analysis:
            print(analysis["message"])
            return
        
        summary = analysis["summary"]
        print("=" * 60)
        print("📊 GIT DIFF ANALYSIS")
        print("=" * 60)
        print(f"\n📁 Total Files Changed: {summary['total_files']}")
        print(f"➕ Lines Added: {summary['lines_added']}")
        print(f"➖ Lines Removed: {summary['lines_removed']}")
        print(f"📈 Net Change: {summary['net_change']:+d}")
        
        print("\n" + "=" * 60)
        print("📂 CHANGES BY FILE TYPE")
        print("=" * 60)
        
        for file_type, data in analysis["by_type"].items():
            if data["count"] == 0:
                continue
            
            print(f"\n{file_type.upper()}: {data['count']} file(s)")
            print(f"  ➕ Added: {data['lines_added']} lines")
            print(f"  ➖ Removed: {data['lines_removed']} lines")
            print(f"  📄 Files:")
            for file_path in data['files']:
                print(f"     - {file_path}")
        
        if analysis["large_changes"]:
            print("\n" + "=" * 60)
            print("⚠️  LARGE CHANGES (>100 lines)")
            print("=" * 60)
            for change in analysis["large_changes"]:
                print(f"  📄 {change['path']}")
                print(f"     Type: {change['type']}")
                print(f"     Lines changed: {change['lines_changed']}")
        
        if analysis["new_files"]:
            print("\n" + "=" * 60)
            print("✨ NEW FILES")
            print("=" * 60)
            for path in analysis["new_files"]:
                print(f"  + {path}")
        
        if analysis["deleted_files"]:
            print("\n" + "=" * 60)
            print("🗑️  DELETED FILES")
            print("=" * 60)
            for path in analysis["deleted_files"]:
                print(f"  - {path}")
        
        print("\n" + "=" * 60)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Analyze git diff to understand code changes"
    )
    parser.add_argument(
        '--staged',
        action='store_true',
        help='Analyze staged changes'
    )
    parser.add_argument(
        '--branch',
        type=str,
        help='Compare against specified branch'
    )
    
    args = parser.parse_args()
    
    analyzer = DiffAnalyzer()
    diff_output = analyzer.get_diff(staged=args.staged, branch=args.branch)
    
    if not diff_output.strip():
        print("No changes detected")
        sys.exit(0)
    
    analyzer.parse_diff(diff_output)
    analysis = analyzer.analyze()
    analyzer.print_analysis(analysis)


if __name__ == '__main__':
    main()



