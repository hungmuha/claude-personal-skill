---
name: pr-review-assistant
description: Reviews pull requests and code changes for quality, security, and best practices. Use when reviewing PRs, checking code changes, or when the user asks to review, check, or analyze code.
allowed-tools: [Read, Grep, Bash, WebFetch]
---

# PR Review Assistant

A comprehensive skill for reviewing pull requests and code changes with intelligent context gathering from Atlassian (Jira & Confluence), GitHub, and other sources.

## Quick Start

When asked to review code, I will:

1. **Parse arguments** - PR URL, branch comparison, or staged changes
2. **Gather context** - Requirements from Atlassian (Jira tickets, Confluence docs), GitHub issues
3. **Analyze the changes** - Understand what code changed and why
4. **Review with context** - Check against requirements, design decisions, and standards
5. **Provide structured feedback** - Context-aware review with specific references

## Review Process

The review process has 5 phases, with intelligent context gathering:

---

### Phase 0: Argument Parsing & Setup

**Invocation patterns:**

```bash
# Pattern 1: GitHub PR URL
/pr-review-assistant https://github.com/org/repo/pull/123

# Pattern 2: Branch comparison
/pr-review-assistant main...feature-branch

# Pattern 3: Default (staged changes)
/pr-review-assistant
```

**Parsing logic:**

```bash
# If argument starts with http/https - it's a PR URL
if [[ "$arg" =~ ^https?:// ]]; then
    # Extract PR info and fetch via gh CLI
    gh pr view "$arg" --json title,body,number,headRefName,baseRefName

# If argument contains ... - it's a branch comparison
elif [[ "$arg" =~ \.\.\. ]]; then
    git diff "$arg"

# Otherwise - staged changes (default)
else
    git diff --staged
fi
```

---

### Phase 1: Code Change Analysis

Understand what changed:

```bash
# Get the diff based on invocation
git diff [--staged|main...feature-branch]

# Parse and categorize with helper script
python scripts/analyze_diff.py
```

**Extract key information:**
- Files changed (source, tests, config)
- Lines added/removed/modified
- Complexity indicators
- Modified functions/classes

---

### Phase 2: Context Gathering (Intelligent)

**Goal:** Gather external context to understand requirements and design decisions.

#### Step 2.1: Extract References

From PR title, description, branch name, and commit messages, extract:

```python
# Run reference extraction
python scripts/extract_references.py

# Identifies:
# - Jira tickets: PROJ-123, ABC-456
# - GitHub issues: #123, #456
# - Wiki references: wiki/auth-design
# - Keywords for search: "OAuth2", "authentication"
```

#### Step 2.2: Detect Available MCP Tools

Check what context sources are available:

```markdown
Available MCP Tools Detection:
- Check for Atlassian MCP (atlassian_* - provides Jira & Confluence)
- Check for GitHub MCP (github_*)
- Check for other documentation tools
```

#### Step 2.3: Fetch Context in Parallel

**Atlassian MCP Context (if available):**

Provides both Jira and Confluence access through a single MCP server.

**Jira Context:**

```bash
# For each Jira ticket found (e.g., PROJ-123)
# Timeout: 5 seconds per ticket

Fetch via Atlassian MCP:
- Ticket title and description
- Acceptance criteria
- Requirements from ticket fields
- Related subtasks
- Comments (especially from PM/QA)

Store in session cache to avoid duplicate fetches
```

**Confluence Context:**

```bash
# Search for design docs related to changes
# Timeout: 15 seconds for search

Search via Atlassian MCP:
1. PR title keywords (e.g., "OAuth2 authentication")
2. Changed file paths (e.g., "auth service API")
3. Architecture Decision Records (ADRs)

Fetch relevant pages and extract:
- Design decisions
- Architecture patterns
- API specifications
- Security requirements
```

**GitHub Context (if available):**

```bash
# Fetch related GitHub resources
# Timeout: 5 seconds per operation

Fetch:
- Full PR description and comments
- Referenced issues (#123)
- Wiki pages matching keywords
- Related discussions
```

#### Step 2.4: Assemble Context

**Overall timeout: 30 seconds for entire context gathering phase**

```markdown
Organize gathered context into:

## 📋 Requirements (from Jira)
- Ticket: PROJ-123
- Feature: [description]
- Acceptance Criteria:
  1. [criterion 1]
  2. [criterion 2]

## 🏗️ Design Decisions (from Confluence)
- Doc: "Authentication Architecture v2"
- Key decisions:
  - [decision 1]
  - [decision 2]

## 🔗 Related Context (from GitHub)
- Issue #456: [description]
- Wiki: /wiki/auth-patterns
- Previous discussions: [links]

## 🔍 Keywords for Review
- [keyword1], [keyword2], [keyword3]
```

**Graceful handling:**

```markdown
IF no MCP tools available:
  → Skip context gathering, proceed with standard review
  → Note: "Reviewing without external context (no MCP servers)"

IF timeout occurs:
  → Use partial results collected so far
  → Note which sources timed out
  → Continue with available context

IF specific tool fails:
  → Log the failure
  → Continue with other sources
  → Note: "Unable to fetch [source] context"
```

---

### Phase 3: Context-Aware Code Review

Apply review checklist WITH gathered context:

#### 3.1 Verify Against Requirements ✨

```markdown
IF requirements gathered from Jira:
  ✓ Does code implement all acceptance criteria?
  ✓ Are edge cases from ticket comments handled?
  ✓ Does scope match ticket description?
  ✓ Are all required fields/features present?
```

#### 3.2 Check Against Design Decisions ✨

```markdown
IF design docs gathered from Confluence:
  ✓ Follows documented architecture patterns?
  ✓ Matches API specifications?
  ✓ Aligns with Architecture Decision Records?
  ✓ Uses recommended libraries/approaches?
```

#### 3.3 Verify Related Issues ✨

```markdown
IF related GitHub issues found:
  ✓ Addresses the reported problem?
  ✓ Considers edge cases from issue comments?
  ✓ Follows suggestions from discussion?
```

#### 3.4 Apply Standard Checklist

Systematically check [CHECKLIST.md](CHECKLIST.md):

- ✅ Code Quality (readability, maintainability, correctness)
- ✅ Security (input validation, auth, data protection)
- ✅ Performance (efficiency, scalability, caching)
- ✅ Testing (coverage, quality, edge cases)
- ✅ Documentation (code docs, user docs)

#### 3.5 Check Conventions

Verify adherence to [CONVENTIONS.md](CONVENTIONS.md):

- Naming conventions
- Code style and formatting
- Architecture patterns
- Error handling patterns

---

### Phase 4: Structured Feedback Generation

Provide comprehensive, context-aware feedback:

```markdown
## Summary
[Brief overview of changes and overall assessment]

**Context Sources:**
- ✓ Jira: PROJ-123 (requirements)
- ✓ Confluence: "Auth Architecture v2" (design)
- ✓ GitHub: Issue #456, wiki/auth-patterns
- ⚠️ Confluence search timed out

---

## 📋 Requirements Coverage (if Jira context available)

Ticket: PROJ-123 - "Add OAuth2 Authentication"

- [X] Support Google provider
- [X] Support GitHub provider
- [ ] Implement token refresh ⚠️ MISSING
- [X] Add logout functionality

---

## 🏗️ Design Alignment (if Confluence context available)

From: "Authentication Architecture v2"

- [X] Uses Authorization Code flow ✓
- [ ] Stores tokens in httpOnly cookies ⚠️ VIOLATED
- [X] Follows repository pattern ✓

---

## ✅ Strengths

What's done well:
- [strength 1]
- [strength 2]

---

## ⚠️ Issues Found

### 🔴 Critical: Must fix before merge

**[Issue Title]**
Context: [Jira PROJ-123 acceptance criteria #2]

File: path/to/file.ext:123

Problem: [What's wrong]
Impact: [Why it matters, how it violates requirements/design]
Suggestion: [How to fix, reference to design doc if applicable]

```code
// Suggested fix
```

### 🟡 Important: Should fix before merge

[Similar structure]

### 🔵 Minor: Nice to have

[Similar structure]

---

## 💡 Suggestions

Optional improvements:
- [suggestion 1]
- [suggestion 2]

---

## 📊 Review Summary

**Context-Based Assessment:**
- Requirements: 3/4 criteria met (75%)
- Design Alignment: 2/3 patterns followed (66%)
- Code Quality: ✓ Good
- Security: ⚠️ Issues found
- Testing: ✓ Adequate

**Recommendation:** [Approve / Request Changes / Needs Discussion]

---

## 📚 References

- Jira: [PROJ-123](link)
- Confluence: [Auth Architecture v2](link)
- GitHub Issue: [#456](link)
- Wiki: [auth-patterns](link)
```

---

### Phase 5: Post-Review Actions

After providing feedback:

```bash
# If reviewing a PR via gh CLI
# Optionally post review as GitHub comment
# (only if user explicitly requests)

gh pr review <pr-number> --comment --body "$(cat review.md)"
```

## Best Practices

### When Reviewing

- **Use context wisely**: Leverage Atlassian (Jira/Confluence) and GitHub context to understand intent
- **Verify requirements**: Check code against documented acceptance criteria
- **Respect design decisions**: Flag deviations from documented architecture
- **Be specific**: Reference exact line numbers, file paths, AND context sources
- **Explain why**: Connect issues to requirements, security, or design principles
- **Be constructive**: Suggest improvements with references to docs/patterns
- **Consider context**: Understand the PR's purpose from tickets and related issues
- **Prioritize**: Use severity based on impact to requirements and production

### Tool Restrictions

This skill uses `allowed-tools` to ensure safe operations:

- **Read**: View file contents
- **Grep**: Search for patterns in code
- **Bash(git:\*)**: Run git commands for analysis
- **Bash(gh:\*)**: Use GitHub CLI for PR information
- **Bash(python:scripts/\*)**: Execute helper scripts in scripts/ directory
- **WebFetch**: Fetch external documentation (if needed)

**MCP Tools (auto-detected):**
- **Atlassian MCP**: Fetch Jira tickets and Confluence documentation
- **GitHub MCP**: Fetch issues, wiki, and discussions

This prevents accidental modifications during review while enabling rich context gathering.

## Usage Examples

### Example 1: Review PR with Full Context

```
User: /pr-review-assistant https://github.com/myorg/myapp/pull/456

I'll:
1. Fetch PR details via gh CLI
2. Extract references (e.g., "PROJ-123" from PR title)
3. Gather context:
   - Fetch Jira ticket PROJ-123 (requirements, acceptance criteria)
   - Search Confluence for related design docs
   - Fetch GitHub issue #456 if referenced
4. Analyze code changes
5. Review against requirements AND standards
6. Provide context-aware feedback showing:
   - Requirements coverage
   - Design alignment
   - Standard code quality review
```

### Example 2: Review Branch Comparison

```
User: /pr-review-assistant main...feature/oauth2

I'll:
1. Run git diff main...feature/oauth2
2. Extract references from commit messages
3. Gather context if ticket references found
4. Analyze changes
5. Provide comprehensive review
```

### Example 3: Review Staged Changes (No Context)

```
User: /pr-review-assistant

I'll:
1. Run git diff --staged
2. Check for ticket references in commit messages
3. Gather context if available (or skip if none)
4. Apply standard checklist
5. Provide feedback
```

### Example 4: Context-Aware Review Output

```
🔍 Analyzing PR: https://github.com/myorg/myapp/pull/456
📥 Fetching PR details... ✓
🎫 Found Jira reference: PROJ-123
📚 Gathering context:
   - Atlassian MCP: Fetching PROJ-123... ✓ (2s)
   - Atlassian MCP: Searching Confluence... ✓ (5s)
   - GitHub: Fetching issue #789... ✓ (1s)

✅ Context gathered from:
   - Jira: PROJ-123 (OAuth2 implementation requirements)
   - Confluence: "Authentication Architecture v2"
   - GitHub: Issue #789 (User authentication feedback)

🔎 Reviewing code against requirements...

---

## Summary
Implementation of OAuth2 authentication for PROJ-123

**Context Sources:**
- ✓ Jira: PROJ-123 (requirements)
- ✓ Confluence: "Auth Architecture v2" (design)
- ✓ GitHub: Issue #789

---

## 📋 Requirements Coverage

Jira PROJ-123: "Add OAuth2 Authentication"

- [X] Support Google OAuth provider ✓
- [X] Support GitHub OAuth provider ✓
- [ ] Implement token refresh ⚠️ MISSING (acceptance criterion #3)
- [X] Add logout functionality ✓

**Coverage: 75% (3/4 criteria met)**

---

## 🏗️ Design Alignment

From Confluence: "Authentication Architecture v2"

- [X] Uses Authorization Code flow ✓
- [ ] Stores tokens in httpOnly cookies ⚠️ VIOLATED
- [X] Implements refresh token rotation ✓

**Alignment: 66% (2/3 patterns followed)**

---

## ⚠️ Issues Found

### 🔴 Critical: Missing Required Feature

**Token Refresh Not Implemented**
Context: Jira PROJ-123, Acceptance Criterion #3

File: src/auth/oauth-provider.ts

Problem: Token refresh endpoint and logic not implemented
Impact: Violates acceptance criteria, users will be logged out after 1 hour
Suggestion: Implement refresh token flow per "Auth Architecture v2" section 3.2

### 🟡 Important: Security Violation

**Tokens Stored in localStorage**
Context: Confluence "Auth Architecture v2", Section 4.1

File: src/auth/token-storage.ts:12

Problem: Using localStorage instead of httpOnly cookies
Impact: Vulnerable to XSS attacks, violates security design decision
Suggestion: Migrate to httpOnly cookie storage as documented

[... rest of review ...]
```

## Customization

You can customize this skill for your team by editing:

- **CONVENTIONS.md**: Add your team's specific coding standards
- **CHECKLIST.md**: Modify review criteria to match your priorities
- **scripts/**: Add custom analysis tools for your tech stack

**Context Gathering Customization:**

- Configure Atlassian MCP for your Jira/Confluence instances
- Configure GitHub MCP for your repositories
- Adjust timeout values in Phase 2 if needed
- Add custom reference patterns in `scripts/extract_references.py`

## Dependencies

**Required:**
- Git (for diff analysis)
- Python 3.6+ (for helper scripts)

**Optional (for enhanced context):**
- GitHub CLI (`gh`) - for PR analysis
- Atlassian MCP server - for Jira/Confluence context
- GitHub MCP server - for issues/wiki context

No Python packages required.

## Tips for Better Reviews

### Code Review
1. **Review small PRs**: Easier to give thorough feedback
2. **Run tests first**: Verify changes work as intended
3. **Check commit history**: Look for logical progression
4. **Consider alternatives**: Is there a simpler approach?
5. **Look for tests**: Are changes adequately tested?

### Context Gathering
1. **Always check ticket first**: Understanding requirements prevents misaligned reviews
2. **Look for design docs**: Architecture decisions explain "why"
3. **Read related issues**: Previous discussions provide valuable context
4. **Note missing context**: If ticket lacks details, flag it in review
5. **Cache awareness**: First ticket fetch may be slow, subsequent are cached

### When Context is Missing
- If no Jira ticket referenced → Ask if one should be created
- If no Confluence docs found → Note potential documentation gap
- If design seems ad-hoc → Suggest creating ADR (Architecture Decision Record)
- Review still proceeds with standard checklist when context unavailable

---

## Workflow Summary

```
User invokes skill → Parse arguments → Fetch code changes
                                              ↓
                                    Extract references (tickets, issues)
                                              ↓
                           Detect available MCP tools (Atlassian, GitHub)
                                              ↓
                        Gather context in parallel (30s timeout)
                                              ↓
                          Review code against context + standards
                                              ↓
                        Generate structured, context-aware feedback
```

---

For detailed review criteria, see [CHECKLIST.md](CHECKLIST.md).
For coding conventions, see [CONVENTIONS.md](CONVENTIONS.md).



