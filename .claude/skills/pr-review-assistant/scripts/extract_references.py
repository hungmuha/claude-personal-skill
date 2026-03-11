#!/usr/bin/env python3
"""
Extract references from PR/commit text for context gathering.

Identifies:
- Jira tickets (e.g., PROJ-123, ABC-456)
- GitHub issues (e.g., #123, #456)
- Wiki references (e.g., wiki/auth-design)
- Keywords for searching documentation

Usage:
    python extract_references.py < input.txt
    python extract_references.py --text "PROJ-123: Add OAuth2 support"
"""

import re
import sys
import json
import argparse
from typing import List, Dict, Set


class ReferenceExtractor:
    """Extract various reference types from text."""

    # Jira ticket pattern: PROJECT-123
    JIRA_PATTERN = r'\b([A-Z][A-Z0-9]{1,10}-\d+)\b'

    # GitHub issue pattern: #123
    GITHUB_ISSUE_PATTERN = r'#(\d+)'

    # Wiki reference pattern: wiki/page-name
    WIKI_PATTERN = r'wiki/([a-zA-Z0-9_-]+)'

    # Common technical keywords to ignore
    IGNORED_KEYWORDS = {
        'the', 'and', 'for', 'with', 'from', 'this', 'that',
        'add', 'fix', 'update', 'remove', 'delete', 'create',
        'test', 'tests', 'testing'
    }

    def __init__(self):
        self.jira_tickets: Set[str] = set()
        self.github_issues: Set[int] = set()
        self.wiki_pages: Set[str] = set()
        self.keywords: Set[str] = set()

    def extract_jira_tickets(self, text: str) -> List[str]:
        """Extract Jira ticket references."""
        matches = re.findall(self.JIRA_PATTERN, text)
        self.jira_tickets.update(matches)
        return matches

    def extract_github_issues(self, text: str) -> List[int]:
        """Extract GitHub issue numbers."""
        matches = re.findall(self.GITHUB_ISSUE_PATTERN, text)
        issues = [int(m) for m in matches]
        self.github_issues.update(issues)
        return issues

    def extract_wiki_pages(self, text: str) -> List[str]:
        """Extract wiki page references."""
        matches = re.findall(self.WIKI_PATTERN, text)
        self.wiki_pages.update(matches)
        return matches

    def extract_keywords(self, text: str, min_length: int = 4) -> List[str]:
        """
        Extract meaningful keywords for searching documentation.

        Looks for:
        - Capitalized technical terms (OAuth2, JWT, API)
        - Multi-word phrases in quotes
        - camelCase or PascalCase identifiers
        """
        keywords = set()

        # Quoted phrases
        quoted = re.findall(r'"([^"]+)"', text)
        keywords.update(q for q in quoted if len(q) >= min_length)

        # Capitalized technical terms (OAuth2, JWT, API, etc.)
        cap_terms = re.findall(r'\b[A-Z][a-zA-Z0-9]*(?:[A-Z][a-z0-9]*)*\b', text)
        keywords.update(t for t in cap_terms if len(t) >= min_length)

        # camelCase/PascalCase identifiers
        camel_case = re.findall(r'\b[a-z]+[A-Z][a-zA-Z0-9]*\b', text)
        keywords.update(c for c in camel_case if len(c) >= min_length)

        # Filter out ignored keywords
        keywords = {k for k in keywords if k.lower() not in self.IGNORED_KEYWORDS}

        self.keywords.update(keywords)
        return list(keywords)

    def extract_all(self, text: str) -> Dict:
        """Extract all reference types from text."""
        self.extract_jira_tickets(text)
        self.extract_github_issues(text)
        self.extract_wiki_pages(text)
        self.extract_keywords(text)

        return self.get_results()

    def get_results(self) -> Dict:
        """Get all extracted references as a dictionary."""
        return {
            'jira_tickets': sorted(list(self.jira_tickets)),
            'github_issues': sorted(list(self.github_issues)),
            'wiki_pages': sorted(list(self.wiki_pages)),
            'keywords': sorted(list(self.keywords))
        }


def main():
    parser = argparse.ArgumentParser(
        description='Extract references from PR/commit text'
    )
    parser.add_argument(
        '--text',
        help='Text to extract from (if not provided, reads from stdin)'
    )
    parser.add_argument(
        '--format',
        choices=['json', 'simple'],
        default='json',
        help='Output format (default: json)'
    )

    args = parser.parse_args()

    # Get input text
    if args.text:
        text = args.text
    else:
        text = sys.stdin.read()

    # Extract references
    extractor = ReferenceExtractor()
    results = extractor.extract_all(text)

    # Output results
    if args.format == 'json':
        print(json.dumps(results, indent=2))
    else:
        # Simple format for bash scripts
        if results['jira_tickets']:
            print(f"JIRA_TICKETS={','.join(results['jira_tickets'])}")
        if results['github_issues']:
            issues = ','.join(str(i) for i in results['github_issues'])
            print(f"GITHUB_ISSUES={issues}")
        if results['wiki_pages']:
            print(f"WIKI_PAGES={','.join(results['wiki_pages'])}")
        if results['keywords']:
            print(f"KEYWORDS={','.join(results['keywords'])}")


if __name__ == '__main__':
    main()
