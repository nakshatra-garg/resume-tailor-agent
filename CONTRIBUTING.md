# Contributing to Resume Tailor Agent

Thank you for your interest in contributing to Resume Tailor Agent! We welcome contributions from the community.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [How to Contribute](#how-to-contribute)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Enhancements](#suggesting-enhancements)

## Code of Conduct

This project adheres to a code of conduct. By participating, you are expected to uphold this code. Please be respectful and constructive in your interactions.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Set up your development environment
4. Create a new branch for your contribution
5. Make your changes
6. Test your changes
7. Submit a pull request

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- A Groq or OpenAI API key for testing

### Setup Steps

```bash
# Clone your fork
git clone https://github.com/yourusername/resume-tailor-agent.git
cd resume-tailor-agent

# Add upstream remote
git remote add upstream https://github.com/original/resume-tailor-agent.git

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
# Edit .env with your API key
```

## How to Contribute

### Types of Contributions

We welcome many types of contributions:

- **Bug fixes**: Fix issues reported in the issue tracker
- **New features**: Add new functionality
- **Documentation**: Improve README, docstrings, or add examples
- **Tests**: Add or improve test coverage
- **Performance**: Optimize existing code
- **UI/UX**: Improve the web or CLI interface

### Contribution Workflow

1. **Check existing issues**: Look for existing issues or create a new one
2. **Discuss**: Comment on the issue to discuss your approach
3. **Fork & Branch**: Create a feature branch from `main`
4. **Implement**: Write your code following our standards
5. **Test**: Ensure all tests pass and add new tests if needed
6. **Commit**: Write clear commit messages
7. **Push**: Push to your fork
8. **PR**: Open a pull request with a clear description

## Coding Standards

### Python Style Guide

We follow PEP 8 with some modifications:

- Use 4 spaces for indentation
- Maximum line length: 100 characters
- Use type hints where possible
- Write docstrings for all functions and classes

### Code Formatting

```python
# Good example
def tailor_resume(resume_text: str, job_description: str) -> str:
    """
    Tailor resume to match job description.

    Args:
        resume_text: Original resume text
        job_description: Job description text

    Returns:
        Tailored resume text
    """
    result = self.resume_chain.invoke({
        "resume": resume_text,
        "job_description": job_description
    })
    return result.content
```

### Naming Conventions

- **Variables**: `snake_case`
- **Functions**: `snake_case`
- **Classes**: `PascalCase`
- **Constants**: `UPPER_SNAKE_CASE`
- **Private methods**: `_leading_underscore`

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_agent.py

# Run with coverage
pytest --cov=. tests/
```

### Writing Tests

- Add tests for new features
- Ensure tests are isolated and reproducible
- Use descriptive test names
- Mock external API calls

Example:

```python
def test_resume_tailoring():
    """Test that resume tailoring returns non-empty string."""
    agent = ResumeTailorAgent()
    result = agent.tailor_resume("Sample resume", "Sample job desc")
    assert isinstance(result, str)
    assert len(result) > 0
```

## Pull Request Process

### Before Submitting

- [ ] Code follows project style guidelines
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated if needed
- [ ] Commit messages are clear and descriptive
- [ ] No sensitive data (API keys, passwords) in commits

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Other (describe)

## Testing
Describe how you tested your changes

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests passing
```

### Review Process

1. At least one maintainer will review your PR
2. Address any feedback or requested changes
3. Once approved, a maintainer will merge your PR
4. Your contribution will be credited in the changelog

## Reporting Bugs

### Before Reporting

- Check if the bug has already been reported
- Verify you're using the latest version
- Test with a clean environment

### Bug Report Template

```markdown
**Describe the bug**
Clear description of what the bug is

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen

**Actual behavior**
What actually happened

**Screenshots**
If applicable, add screenshots

**Environment:**
- OS: [e.g., Ubuntu 22.04]
- Python version: [e.g., 3.11]
- Package versions: [run `pip list`]

**Additional context**
Any other relevant information
```

## Suggesting Enhancements

### Enhancement Template

```markdown
**Is your feature request related to a problem?**
Clear description of the problem

**Describe the solution you'd like**
Clear description of what you want to happen

**Describe alternatives you've considered**
Alternative solutions or features

**Additional context**
Any other context, screenshots, or examples

**Would you like to implement this?**
[ ] Yes, I'd like to implement this
[ ] No, just suggesting
```

## Project Structure

```
resume-tailor-agent/
├── agent.py              # Main LangChain agent
├── pdf_parser.py         # PDF parsing logic
├── pdf_generator.py      # PDF generation logic
├── config.py             # Configuration management
├── cli.py                # CLI interface
├── app.py                # Streamlit web interface
├── tests/                # Test directory (create if needed)
│   ├── __init__.py
│   ├── test_agent.py
│   ├── test_parser.py
│   └── test_generator.py
├── docs/                 # Additional documentation
└── examples/             # Example files
```

## Development Tips

### Useful Commands

```bash
# Format code with black
black .

# Sort imports
isort .

# Lint code
pylint *.py

# Type check
mypy .

# Check for common issues
flake8
```

### Testing with Different LLM Providers

Test your changes with both Groq and OpenAI:

```python
# Test with Groq
LLM_PROVIDER=groq python cli.py tailor -r test.pdf -j job.pdf

# Test with OpenAI
LLM_PROVIDER=openai python cli.py tailor -r test.pdf -j job.pdf
```

## Questions?

If you have questions:

1. Check the [README](README.md) and documentation
2. Search existing [GitHub Issues](https://github.com/yourusername/resume-tailor-agent/issues)
3. Ask in [GitHub Discussions](https://github.com/yourusername/resume-tailor-agent/discussions)
4. Contact maintainers

## Recognition

Contributors will be:
- Listed in the project's contributors page
- Credited in release notes
- Mentioned in the changelog

Thank you for contributing to Resume Tailor Agent! 🎉
