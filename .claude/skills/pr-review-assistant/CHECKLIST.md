# PR Review Checklist

This checklist provides comprehensive criteria for reviewing pull requests. Use this as a systematic guide to ensure thorough, consistent reviews.

## 🎯 Overview & Context

### Before Starting Review

- [ ] **Understand the purpose**: Read PR description and linked issues
- [ ] **Check size**: Is this PR focused and reasonably sized?
- [ ] **Review context**: What problem does this solve?
- [ ] **Check branch**: Is it branched from the correct base?

---

## 📋 Context Verification (if external context available)

### Requirements Alignment (from Jira)

When Jira ticket is referenced:

- [ ] **Ticket exists and accessible**: Ticket can be fetched and read
- [ ] **All acceptance criteria met**: Each criterion is addressed in code
- [ ] **Scope matches ticket**: No unrelated changes included
- [ ] **Edge cases from comments**: Issues raised in ticket comments are handled
- [ ] **Required fields implemented**: All mandatory features present
- [ ] **Status appropriate**: Ticket is in correct state for review

### Design Compliance (from Confluence)

When design docs are available:

- [ ] **Follows architecture patterns**: Matches documented system design
- [ ] **Uses approved technologies**: Libraries/frameworks match standards
- [ ] **Respects ADRs**: Aligns with Architecture Decision Records
- [ ] **API design consistency**: Endpoints follow documented conventions
- [ ] **Security requirements met**: Implements documented security measures
- [ ] **Data model compliance**: Database changes match schema specs

### Issue Resolution (from GitHub)

When related issues are referenced:

- [ ] **Addresses root cause**: Fixes the actual problem, not symptoms
- [ ] **Covers reported scenarios**: All examples from issue work
- [ ] **Considers edge cases**: Handles cases mentioned in comments
- [ ] **Follows suggested approach**: Uses recommended solution if provided
- [ ] **Includes requested tests**: Tests cover scenarios from issue

### Documentation Consistency

- [ ] **Matches wiki guidance**: Follows patterns from GitHub wiki
- [ ] **Updates related docs**: Changes reflected in Confluence/wiki
- [ ] **References valid**: Links to tickets/docs are correct
- [ ] **Context traceable**: Clear connection to requirements

---

## 💻 Code Quality

### Readability

- [ ] **Clear naming**: Variables, functions, classes have descriptive names
- [ ] **Consistent style**: Follows project conventions
- [ ] **Appropriate comments**: Complex logic is explained
- [ ] **No commented code**: Dead code is removed
- [ ] **Logical organization**: Code is well-structured

### Maintainability

- [ ] **DRY principle**: No unnecessary duplication
- [ ] **Single responsibility**: Functions/classes do one thing well
- [ ] **Appropriate complexity**: Not over-engineered or too simplistic
- [ ] **Clear abstractions**: Interfaces and abstractions make sense
- [ ] **Backwards compatibility**: Breaking changes are documented

### Correctness

- [ ] **Logic is sound**: Algorithm/approach is correct
- [ ] **Edge cases handled**: Boundary conditions considered
- [ ] **No obvious bugs**: Code does what it's supposed to do
- [ ] **Type safety**: Types are correct (if using typed language)
- [ ] **Null safety**: Null/undefined cases handled

## 🔒 Security

### Input Validation

- [ ] **User input validated**: All external input is sanitized
- [ ] **SQL injection**: Parameterized queries used
- [ ] **XSS prevention**: Output is properly escaped
- [ ] **Path traversal**: File paths are validated
- [ ] **CSRF protection**: State-changing operations are protected

### Authentication & Authorization

- [ ] **Auth checks**: Proper authentication required
- [ ] **Permission checks**: Authorization verified
- [ ] **Session handling**: Sessions managed securely
- [ ] **Token management**: Tokens properly validated

### Data Protection

- [ ] **Sensitive data**: No secrets in code
- [ ] **Encryption**: Sensitive data encrypted
- [ ] **Secure transmission**: HTTPS/TLS used
- [ ] **Data minimization**: Only necessary data collected
- [ ] **Audit logging**: Security events logged

### Dependencies

- [ ] **Known vulnerabilities**: Dependencies scanned
- [ ] **Up to date**: Dependencies reasonably current
- [ ] **Minimal dependencies**: No unnecessary packages

## ⚡ Performance

### Efficiency

- [ ] **Algorithm efficiency**: Reasonable time/space complexity
- [ ] **Database queries**: Optimized, no N+1 queries
- [ ] **Caching strategy**: Appropriate use of caching
- [ ] **Lazy loading**: Resources loaded when needed
- [ ] **Pagination**: Large datasets paginated

### Scalability

- [ ] **Resource usage**: Memory/CPU usage reasonable
- [ ] **Concurrent access**: Thread-safe where needed
- [ ] **Rate limiting**: API endpoints protected
- [ ] **Async operations**: Long-running tasks handled properly

### Network

- [ ] **API calls minimized**: Batched where possible
- [ ] **Payload size**: Data transfer optimized
- [ ] **Timeout handling**: Network calls have timeouts

## 🧪 Testing

### Test Coverage

- [ ] **Unit tests**: Core logic tested
- [ ] **Integration tests**: Component interactions tested
- [ ] **Edge cases**: Boundary conditions covered
- [ ] **Error paths**: Failure scenarios tested
- [ ] **Test quality**: Tests are meaningful, not just for coverage

### Test Implementation

- [ ] **Clear test names**: Test purpose is obvious
- [ ] **Arrange-Act-Assert**: Tests are well-structured
- [ ] **No flaky tests**: Tests are deterministic
- [ ] **Fast tests**: Tests run quickly
- [ ] **Isolated tests**: No test interdependencies

### Manual Testing

- [ ] **Functionality verified**: Feature works as expected
- [ ] **UI/UX tested**: User interface is intuitive
- [ ] **Cross-browser**: Works in target browsers
- [ ] **Mobile responsive**: Works on mobile devices
- [ ] **Accessibility**: Meets accessibility standards

## 📚 Documentation

### Code Documentation

- [ ] **Public API documented**: Functions/methods have docstrings
- [ ] **Complex logic explained**: Non-obvious code has comments
- [ ] **Examples provided**: Usage examples where helpful
- [ ] **Types documented**: Parameter and return types clear

### User Documentation

- [ ] **README updated**: Changes reflected in README
- [ ] **Changelog updated**: Version history maintained
- [ ] **API docs updated**: Endpoints documented
- [ ] **Migration guide**: Breaking changes explained

### Developer Documentation

- [ ] **Architecture docs**: Design decisions documented
- [ ] **Setup instructions**: Local development explained
- [ ] **Deployment notes**: Deployment steps documented

## 🏗️ Architecture

### Design

- [ ] **Follows patterns**: Consistent with existing architecture
- [ ] **Separation of concerns**: Layers properly separated
- [ ] **Dependency direction**: Dependencies point correctly
- [ ] **Interface design**: Clean contracts between components
- [ ] **Configuration**: Settings externalized appropriately

### Database

- [ ] **Schema changes**: Migrations provided
- [ ] **Indexes**: Appropriate indexes created
- [ ] **Constraints**: Data integrity enforced
- [ ] **Backwards compatible**: Safe to deploy

### API Design

- [ ] **RESTful/consistent**: Follows API conventions
- [ ] **Versioning**: API versioned if needed
- [ ] **Error responses**: Clear error messages
- [ ] **Status codes**: Appropriate HTTP codes used

## 🚀 Deployment

### CI/CD

- [ ] **Pipeline passes**: All checks green
- [ ] **Build successful**: Code compiles/builds
- [ ] **Tests pass**: All tests passing
- [ ] **Linters pass**: Code style checks pass

### Release Readiness

- [ ] **Environment config**: Environment variables documented
- [ ] **Feature flags**: Gated appropriately if needed
- [ ] **Rollback plan**: Can safely revert if needed
- [ ] **Monitoring**: Metrics/logging in place
- [ ] **Alerts configured**: Errors will be detected

## 🐛 Error Handling

### Robustness

- [ ] **Errors caught**: Exceptions handled appropriately
- [ ] **Error messages**: Clear, actionable error messages
- [ ] **Logging**: Errors logged with context
- [ ] **Graceful degradation**: Fails gracefully
- [ ] **Retry logic**: Transient failures retried appropriately

## 🎨 UI/UX (for frontend changes)

### User Interface

- [ ] **Intuitive**: Easy to understand and use
- [ ] **Consistent**: Matches existing design
- [ ] **Responsive**: Works on all screen sizes
- [ ] **Accessible**: WCAG compliant
- [ ] **Performance**: Loads quickly, feels fast

### User Experience

- [ ] **Loading states**: User knows something is happening
- [ ] **Error states**: Errors displayed clearly
- [ ] **Empty states**: Handles no data gracefully
- [ ] **Confirmation**: Destructive actions confirmed
- [ ] **Feedback**: User gets feedback on actions

## 📊 Severity Guidelines

Use these to prioritize issues:

### 🔴 Critical (Must Fix)

- Security vulnerabilities
- Data loss risks
- Production-breaking bugs
- Performance issues causing outages

### 🟡 Important (Should Fix)

- Logic errors in non-critical paths
- Poor error handling
- Missing tests for important functionality
- Significant technical debt
- Confusing code without comments

### 🔵 Minor (Nice to Have)

- Style inconsistencies
- Minor refactoring opportunities
- Better variable names
- Additional comments for clarity
- Small optimization opportunities

## 📝 Review Comments Template

When providing feedback, structure comments like this:

```
**[Severity] Category: Issue**

File: path/to/file.ext:123

Problem: Description of what's wrong
Impact: Why this matters
Suggestion: How to fix it

Example:
```code
// suggested fix
```
```

## 🎯 Final Checklist

Before approving:

- [ ] All critical issues addressed
- [ ] Important issues resolved or documented as technical debt
- [ ] Tests pass
- [ ] Documentation updated
- [ ] No secrets or sensitive data committed
- [ ] Code follows project conventions

## 📚 References

- [Code Review Best Practices](https://google.github.io/eng-practices/review/)
- [OWASP Security Guidelines](https://owasp.org/www-project-web-security-testing-guide/)
- [WCAG Accessibility Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)


