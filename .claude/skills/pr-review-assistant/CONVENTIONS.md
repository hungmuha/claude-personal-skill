# Coding Conventions & Standards

This document outlines coding conventions and best practices for consistent, maintainable code. Customize these to match your team's standards.

## 🎯 General Principles

### Code Philosophy

1. **Clarity over cleverness**: Write code for humans first, computers second
2. **Consistency over personal preference**: Follow team standards
3. **Simple over complex**: Prefer straightforward solutions
4. **Tested over untested**: All code should have tests
5. **Documented over mysterious**: Explain the why, not just the what

### Golden Rules

- **Boy Scout Rule**: Leave code better than you found it
- **YAGNI**: You Aren't Gonna Need It - don't build for imaginary futures
- **DRY**: Don't Repeat Yourself - but don't over-abstract either
- **KISS**: Keep It Simple, Stupid

## 📝 Naming Conventions

### General Naming

- **Be descriptive**: Names should reveal intent
- **Be consistent**: Use the same term for the same concept
- **Be pronounceable**: Names should be speakable
- **Be searchable**: Avoid single-letter names (except loop counters)
- **Avoid abbreviations**: Unless widely understood (HTTP, API, etc.)

### By Language

#### Python

```python
# Variables and functions: snake_case
user_count = 42
def calculate_total_price(items):
    pass

# Classes: PascalCase
class UserAccount:
    pass

# Constants: UPPER_SNAKE_CASE
MAX_RETRY_COUNT = 3
API_TIMEOUT_SECONDS = 30

# Private methods/variables: leading underscore
def _internal_helper():
    pass
```

#### JavaScript/TypeScript

```javascript
// Variables and functions: camelCase
const userCount = 42;
function calculateTotalPrice(items) {}

// Classes: PascalCase
class UserAccount {}

// Constants: UPPER_SNAKE_CASE
const MAX_RETRY_COUNT = 3;
const API_TIMEOUT_MS = 30000;

// Private (TypeScript): # prefix or private keyword
class Example {
  #privateField;
  private privateMethod() {}
}
```

#### Java

```java
// Variables and methods: camelCase
int userCount = 42;
public void calculateTotalPrice(List<Item> items) {}

// Classes: PascalCase
public class UserAccount {}

// Constants: UPPER_SNAKE_CASE
public static final int MAX_RETRY_COUNT = 3;

// Interfaces: PascalCase with 'I' prefix (optional, team dependent)
public interface IPaymentProcessor {}
```

### Specific Naming Patterns

#### Boolean Variables

Prefix with `is`, `has`, `can`, `should`:

```python
is_active = True
has_permission = False
can_edit = True
should_retry = False
```

#### Collections

Use plural nouns:

```python
users = []
active_sessions = {}
pending_orders = set()
```

#### Functions

- **Actions**: Start with verbs (get, set, create, update, delete, calculate, validate)
- **Predicates**: Start with is/has/can for boolean returns

```python
def get_user(user_id): pass
def create_order(items): pass
def is_valid(email): pass
def has_permission(user, resource): pass
```

## 🏗️ Code Structure

### File Organization

```
src/
├── controllers/     # Request handlers
├── models/         # Data models
├── services/       # Business logic
├── repositories/   # Data access
├── utils/          # Helper functions
├── middleware/     # Request middleware
└── config/         # Configuration
```

### Function Length

- **Ideal**: 5-15 lines
- **Maximum**: 50 lines
- **If longer**: Break into smaller functions

### Class Length

- **Ideal**: < 200 lines
- **Maximum**: 500 lines
- **If longer**: Split responsibilities

### Parameter Count

- **Ideal**: 0-3 parameters
- **Maximum**: 5 parameters
- **If more**: Use a configuration object/dictionary

```python
# ❌ Too many parameters
def create_user(name, email, password, age, address, phone, role, department):
    pass

# ✅ Use a config object
def create_user(user_data: dict):
    pass
```

## 💬 Comments & Documentation

### When to Comment

**DO comment:**
- Why decisions were made
- Complex algorithms
- Non-obvious side effects
- Workarounds for bugs
- Public APIs

**DON'T comment:**
- What the code does (make code self-explanatory)
- Redundant information
- Commented-out code (use version control)

### Comment Style

#### Single-line Comments

```python
# This is a single-line comment explaining why, not what
user_count = len(users)  # Inline comment when needed
```

#### Docstrings (Python)

```python
def calculate_discount(price: float, discount_rate: float) -> float:
    """
    Calculate the final price after applying a discount.
    
    Args:
        price: The original price
        discount_rate: Discount rate as a decimal (0.0 to 1.0)
    
    Returns:
        The discounted price
    
    Raises:
        ValueError: If discount_rate is not between 0 and 1
    """
    if not 0 <= discount_rate <= 1:
        raise ValueError("Discount rate must be between 0 and 1")
    return price * (1 - discount_rate)
```

#### JSDoc (JavaScript/TypeScript)

```javascript
/**
 * Calculate the final price after applying a discount.
 * 
 * @param {number} price - The original price
 * @param {number} discountRate - Discount rate as a decimal (0.0 to 1.0)
 * @returns {number} The discounted price
 * @throws {Error} If discountRate is not between 0 and 1
 */
function calculateDiscount(price, discountRate) {
  if (discountRate < 0 || discountRate > 1) {
    throw new Error('Discount rate must be between 0 and 1');
  }
  return price * (1 - discountRate);
}
```

## 🎨 Code Style

### Indentation

- **Python**: 4 spaces
- **JavaScript/TypeScript**: 2 spaces
- **Java**: 4 spaces
- **Never mix tabs and spaces**

### Line Length

- **Maximum**: 80-120 characters (team decides)
- **Break long lines** at logical points

```python
# ❌ Too long
result = some_function(parameter1, parameter2, parameter3, parameter4, parameter5, parameter6)

# ✅ Break at logical points
result = some_function(
    parameter1, parameter2, parameter3,
    parameter4, parameter5, parameter6
)
```

### Whitespace

```python
# ✅ Good spacing
def calculate(a, b):
    result = a + b
    return result

# ❌ Bad spacing
def calculate(a,b):
    result=a+b
    return result
```

### Imports

```python
# Order: standard library, third-party, local
import os
import sys

import requests
import numpy as np

from .models import User
from .utils import validate_email
```

## 🔧 Error Handling

### Exception Handling

```python
# ✅ Specific exceptions
try:
    user = get_user(user_id)
except UserNotFoundError as e:
    logger.error(f"User {user_id} not found: {e}")
    raise
except DatabaseError as e:
    logger.error(f"Database error: {e}")
    return None

# ❌ Bare except
try:
    user = get_user(user_id)
except:  # Don't do this!
    pass
```

### Error Messages

```python
# ✅ Clear, actionable
raise ValueError(f"Email '{email}' is invalid. Must contain @")

# ❌ Vague
raise ValueError("Invalid input")
```

## 🧪 Testing Conventions

### Test File Names

- Python: `test_<module>.py`
- JavaScript: `<module>.test.js` or `<module>.spec.js`

### Test Function Names

```python
def test_user_creation_with_valid_data():
    """Test that users are created successfully with valid data."""
    pass

def test_user_creation_fails_with_invalid_email():
    """Test that user creation raises error for invalid email."""
    pass
```

### Test Structure (Arrange-Act-Assert)

```python
def test_calculate_discount():
    # Arrange: Set up test data
    price = 100.0
    discount_rate = 0.2
    
    # Act: Execute the function
    result = calculate_discount(price, discount_rate)
    
    # Assert: Verify the result
    assert result == 80.0
```

## 🔐 Security Best Practices

### Never Commit

- Passwords
- API keys
- Private keys
- Database credentials
- Tokens

### Use Environment Variables

```python
# ✅ Good
import os
api_key = os.environ.get('API_KEY')

# ❌ Bad
api_key = "sk-1234567890abcdef"
```

### Input Validation

```python
# Always validate user input
def create_user(email: str):
    if not is_valid_email(email):
        raise ValueError(f"Invalid email: {email}")
    # Continue with creation
```

## 🎯 Language-Specific Conventions

### Python Specific

- Follow PEP 8
- Use type hints
- Use f-strings for formatting
- Use context managers for resources

```python
# Type hints
def greet(name: str) -> str:
    return f"Hello, {name}!"

# Context managers
with open('file.txt', 'r') as f:
    content = f.read()
```

### JavaScript/TypeScript Specific

- Use `const` by default, `let` when needed, never `var`
- Use arrow functions for callbacks
- Use async/await over promises chains
- Use template literals

```typescript
// Arrow functions
const greet = (name: string): string => `Hello, ${name}!`;

// Async/await
async function fetchUser(id: string): Promise<User> {
  const response = await fetch(`/api/users/${id}`);
  return await response.json();
}
```

### Java Specific

- Use Optional instead of null
- Use streams for collection operations
- Follow Oracle Java conventions
- Use meaningful exception types

```java
// Optional
public Optional<User> findUser(String id) {
    return userRepository.findById(id);
}

// Streams
List<String> activeUserNames = users.stream()
    .filter(User::isActive)
    .map(User::getName)
    .collect(Collectors.toList());
```

## 🚀 Performance Guidelines

### General

- Don't optimize prematurely
- Profile before optimizing
- Optimize for readability first
- Cache expensive operations
- Use appropriate data structures

### Database

```python
# ✅ Fetch related data efficiently
users = User.objects.select_related('profile').all()

# ❌ N+1 query problem
users = User.objects.all()
for user in users:
    profile = user.profile  # Separate query each time!
```

## 📚 Git Commit Conventions

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding/updating tests
- `chore`: Maintenance tasks

### Example

```
feat(auth): add OAuth2 authentication

Implement OAuth2 authentication flow for Google and GitHub.
Includes token refresh and revocation.

Closes #123
```

## 🎯 Code Review Guidelines

### What to Look For

1. **Correctness**: Does it work?
2. **Design**: Is it well-structured?
3. **Readability**: Is it clear?
4. **Tests**: Is it tested?
5. **Security**: Is it safe?
6. **Performance**: Is it efficient?

### Review Comment Style

```
**Issue**: [Describe the problem]
**Why**: [Explain the impact]
**Suggestion**: [Propose a solution]

# Example:
**Issue**: This query will cause an N+1 problem
**Why**: Each user will trigger a separate database query
**Suggestion**: Use select_related() to fetch profiles in one query
```

## 📝 Documentation Standards

### README Structure

1. Project name and description
2. Installation instructions
3. Quick start guide
4. API documentation
5. Contributing guidelines
6. License

### Inline Documentation

- Public APIs: Always document
- Private functions: Document if complex
- Complex algorithms: Explain approach
- Workarounds: Explain why needed

---

**Remember**: These are guidelines, not laws. Use judgment. The goal is readable, maintainable, consistent code that your team can work with effectively.

**Customize this document** to match your team's specific standards and preferences.


