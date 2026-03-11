# Claude Skills - Best Practice Examples

This repository demonstrates best practices for creating Claude Code Agent Skills based on the [official documentation](https://code.claude.com/docs/en/skills).

## 📁 Project Structure

```
claude-skills/
├── README.md
└── .claude/
    └── skills/
        ├── pr-review-assistant/     # Example: Code review skill
        │   ├── SKILL.md             # Main skill file (required)
        │   ├── CHECKLIST.md         # Progressive disclosure: detailed review criteria
        │   ├── CONVENTIONS.md       # Progressive disclosure: code style guidelines
        │   └── scripts/
        │       └── analyze_diff.py  # Helper utility for git diff analysis
        └── skill-creator/           # Meta-skill: Creates new skills
            ├── SKILL.md             # Main skill creation guide
            ├── TEMPLATES.md         # 10+ ready-to-use skill templates
            └── EXAMPLES.md          # Real-world skill creation examples
```

## 🎯 Included Skills

### 1. PR Review Assistant

A comprehensive skill that helps review pull requests using team standards, coding conventions, and best practices.

**Triggers when you say:**
- "Review this PR"
- "Check my changes"
- "Analyze this pull request"
- "What issues do you see in this code?"

**Features:**
- ✅ Clear, keyword-rich description for accurate triggering
- ✅ Progressive disclosure with supporting files
- ✅ Tool restrictions for read-only safety
- ✅ Structured review checklist
- ✅ Helper script for git diff analysis
- ✅ Team conventions and coding standards

### 2. Skill Creator (Meta-Skill)

A meta-skill that helps you create new Claude skills following official best practices. This skill teaches Claude how to build well-structured skills.

**Triggers when you say:**
- "Create a skill for..."
- "Build a new skill that..."
- "Help me make a skill"
- "Generate a skill for..."

**Features:**
- ✅ Comprehensive skill creation guidance
- ✅ 10+ ready-to-use templates
- ✅ Real-world examples with full code
- ✅ YAML frontmatter validation
- ✅ Progressive disclosure patterns
- ✅ Tool restriction recommendations
- ✅ Automatic structure verification

## 🚀 Installation

### Option 1: Use as Project Skill (Recommended)

Clone this repository to use the skills in this project:

```bash
git clone <your-repo-url> claude-skills
cd claude-skills
```

The `.claude/skills/` directory will be automatically recognized by Claude Code.

### Option 2: Install as Personal Skill

Copy the skill to your personal skills directory to use across all projects:

```bash
cp -r .claude/skills/pr-review-assistant ~/.claude/skills/
```

### Option 3: Fork and Customize

Fork this repository and modify the skills to match your team's standards:

1. Edit `CONVENTIONS.md` with your team's coding standards
2. Customize `CHECKLIST.md` with your review criteria
3. Update tool restrictions in `SKILL.md` as needed
4. Commit and share with your team

## 📚 Best Practices Demonstrated

This example skill showcases all key best practices from the official documentation:

### 1. **Clear, Discoverable Descriptions**
```yaml
description: Reviews pull requests and code changes for quality, security, and best practices. Use when reviewing PRs, checking code changes, or when the user asks to review, check, or analyze code.
```

Includes trigger words users naturally say: "review", "check", "analyze", "PR", "pull request"

### 2. **Progressive Disclosure**
- Main `SKILL.md` stays focused with quick start
- Supporting files provide depth without cluttering context
- Files loaded only when referenced

### 3. **Tool Restrictions for Safety**
```yaml
allowed-tools: [Read, Grep, Bash(git:*, python:scripts/*)]
```

Limits to:
- Read-only file operations
- Git commands (safe for analysis)
- Only scripts in the scripts/ directory

### 4. **Proper YAML Frontmatter**
- Starts on line 1 (no blank lines before `---`)
- Required fields: `name`, `description`
- Optional fields: `allowed-tools`
- Uses spaces for indentation (not tabs)

### 5. **Supporting Files with Clear Purpose**
- `CHECKLIST.md` - Detailed review criteria
- `CONVENTIONS.md` - Team coding standards
- `scripts/` - Reusable utilities

### 6. **Executable Scripts**
Helper scripts are properly structured and documented:
```python
#!/usr/bin/env python3
"""
Analyzes git diff output to identify changes and complexity.
"""
```

## 🧪 Testing Your Skills

### Test PR Review Assistant

1. **Verify the skill is loaded:**
```
Ask Claude: "What Skills are available?"
```

2. **Test with a trigger phrase:**
```
Ask Claude: "Review my staged changes"
```

3. **Verify tool restrictions:**
The skill should only use Read, Grep, and specific Bash commands.

### Test Skill Creator

1. **Create a new skill:**
```
Ask Claude: "Create a skill for generating commit messages"
```

2. **Watch it work:**
Claude will ask clarifying questions, choose a template, and generate the complete skill structure.

3. **Verify the created skill:**
Check `.claude/skills/` for your new skill!

## 📖 Documentation Reference

- [Official Skills Documentation](https://code.claude.com/docs/en/skills)
- [Creating Your First Skill](https://code.claude.com/docs/en/skills#create-your-first-skill)
- [Agent Skills Overview](https://code.claude.com/docs/en/skills#how-skills-work)

## 🤝 Contributing

Feel free to submit issues or pull requests to improve these example skills!

## 📄 License

This project is provided as-is for educational purposes demonstrating Claude Code skill development best practices.

