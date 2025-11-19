# Contributing to Multi-Agent Dialogue System

Thank you for your interest in contributing to the Multi-Agent Dialogue System!

## Development Setup

1. Fork and clone the repository
2. Install dependencies: `uv sync --all-extras`
3. Install pre-commit hooks: `uv run pre-commit install`
4. Create a new branch: `git checkout -b feature/your-feature-name`

## Code Quality Standards

This project maintains strict code quality standards:

### Type Safety
- All functions must have complete type annotations
- Must pass `mypy --strict` with zero errors
- Use Protocol and ABC for interfaces

### Design Principles
- Follow SOLID principles
- DRY (Don't Repeat Yourself)
- KISS (Keep It Simple, Stupid)
- YAGNI (You Aren't Gonna Need It)

### Code Style
- Format with black (line length 100)
- Lint with ruff
- Follow PEP 8 and PEP 484
- Use Google-style docstrings

### Testing
- Write tests before implementation (TDD)
- Test coverage >80%
- Use property-based testing with Hypothesis
- Maintain golden master tests

## Commit Convention

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `test`: Adding or updating tests
- `build`: Build system changes
- `ci`: CI/CD changes
- `chore`: Other changes

### Examples
```
feat(session): add session creation functionality
fix(interrupt): correct interrupt score calculation
docs(readme): update installation instructions
test(property): add property test for agent ID uniqueness
```

## Pull Request Process

1. Ensure all tests pass: `uv run pytest`
2. Ensure code quality checks pass:
   - `uv run black --check src tests`
   - `uv run ruff check src tests`
   - `uv run mypy src tests`
3. Update documentation if needed
4. Create a pull request with a clear description
5. Wait for review and address feedback

## Code Review Guidelines

- Be respectful and constructive
- Focus on code quality and correctness
- Suggest improvements with examples
- Approve when all concerns are addressed

## Questions?

Feel free to open an issue for any questions or concerns.
