# Contributing to FinTech Trends Analyst

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

---

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Contribution Guidelines](#contribution-guidelines)
- [Pull Request Process](#pull-request-process)

---

## Code of Conduct

This project adheres to a code of professionalism and respect. By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainers.

---

## How Can I Contribute?

### 1. 🌐 Adding New Data Sources

**What we're looking for:**
- High-quality FinTech news sites, newsletters, or trade publications
- Preference for sources with RSS feeds
- Regional sources (especially Asia-Pacific)
- Specialized crypto/Web3 sources

**How to contribute:**

1. Fork the repository
2. Add source to `data/sources-database.json`:

```json
{
  "your_source_id": {
    "name": "Source Name",
    "type": "news_site | newsletter | trade_publication",
    "url": "https://example.com",
    "rss_feed": "https://example.com/feed",
    "credibility_score": 7.0,  // Be conservative, maintainers may adjust
    "update_frequency": "daily | weekly | monthly",
    "geographic_focus": "region",
    "specialty": ["topic1", "topic2"],
    "last_checked": null,
    "status": "active",
    "region": "asia_pacific | north_america | europe | global"
  }
}
```

3. Update metadata counters
4. Test with RSS collector: `python scripts/rss_collector.py`
5. Submit pull request with description

### 2. 🏢 Adding Companies

**What we're looking for:**
- Important FinTech companies (unicorns, market leaders, innovators)
- Regional champions (especially APAC)
- Emerging players with significance
- Super apps and conglomerates

**How to contribute:**

1. Add company to `data/companies-tracking.json`
2. Include rationale in pull request description
3. Provide sources for company information

### 3. 🔧 Tool Improvements

**Areas for enhancement:**
- RSS collector performance
- Better article filtering
- Duplicate detection
- Error handling
- Logging and monitoring

**Process:**
1. Create issue describing the improvement
2. Discuss approach with maintainers
3. Implement with tests
4. Submit pull request

### 4. 📝 Documentation

**We always need:**
- Usage examples
- Tutorial improvements
- Translation to other languages
- Architecture clarifications

**Easy to contribute:**
- Fix typos
- Improve clarity
- Add screenshots/diagrams

### 5. 🐛 Bug Reports

**Before submitting:**
- Check existing issues
- Try to reproduce the bug
- Collect error messages and logs

**What to include:**
- Python version
- OS
- Steps to reproduce
- Expected vs actual behavior
- Error messages/logs

### 6. 💡 Feature Requests

**Before submitting:**
- Check if feature already exists
- Check existing feature requests

**What to include:**
- Use case description
- Why this would be valuable
- Proposed implementation (optional)

---

## Development Setup

```bash
# 1. Fork and clone
git clone https://github.com/YOUR-USERNAME/fintech-trends-analyst.git
cd fintech-trends-analyst

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install dev dependencies
pip install pytest pytest-cov black flake8

# 5. Create a branch
git checkout -b feature/your-feature-name

# 6. Make changes and test
python scripts/rss_collector.py
pytest tests/

# 7. Format code
black scripts/
flake8 scripts/

# 8. Commit and push
git add .
git commit -m "Description of changes"
git push origin feature/your-feature-name
```

---

## Contribution Guidelines

### Code Style

**Python:**
- Follow PEP 8
- Use `black` for formatting
- Max line length: 100 characters
- Use type hints where appropriate
- Add docstrings for functions and classes

**Example:**
```python
def collect_from_feed(
    source_id: str,
    feed_url: str,
    max_age_days: int = 14
) -> list[dict]:
    """
    Collect articles from a single RSS feed.

    Args:
        source_id: Unique identifier for the source
        feed_url: URL of the RSS feed
        max_age_days: Maximum age of articles to collect (default: 14)

    Returns:
        List of article dictionaries with metadata
    """
    pass
```

**JSON:**
- Use 2-space indentation
- Keep files formatted and valid
- Add comments where helpful (non-standard but allowed in our JSON)

### Commit Messages

Follow conventional commits:

```
feat: Add Bankless newsletter to sources database
fix: Handle RSS feeds without publication dates
docs: Update architecture documentation with data flow
refactor: Improve article deduplication logic
test: Add tests for RSS collector filtering
```

### Testing

**Required for:**
- New Python scripts
- Changes to existing scripts
- Bug fixes

**How to test:**
```bash
# Run tests
pytest

# With coverage
pytest --cov=scripts tests/

# Specific test
pytest tests/test_rss_collector.py
```

### Documentation

**Update documentation when:**
- Adding new features
- Changing existing behavior
- Adding new data sources or categories
- Modifying architecture

**Files to update:**
- `README.md` - For user-facing changes
- `docs/ARCHITECTURE.md` - For structural changes
- `docs/*.md` - For specific subsystem changes

---

## Pull Request Process

### Before Submitting

- ✅ Code follows style guidelines
- ✅ Tests pass (`pytest`)
- ✅ Code is formatted (`black scripts/`)
- ✅ Linting passes (`flake8 scripts/`)
- ✅ Documentation is updated
- ✅ Commit messages follow conventions
- ✅ Branch is up-to-date with main

### PR Description Template

```markdown
## Description
[Clear description of changes]

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Data source addition
- [ ] Company addition
- [ ] Performance improvement

## Testing
[How you tested these changes]

## Checklist
- [ ] Tests pass
- [ ] Code formatted with black
- [ ] Documentation updated
- [ ] No breaking changes (or documented)

## Related Issues
Closes #[issue number]
```

### Review Process

1. **Automated checks** run (linting, tests)
2. **Maintainer review** (1-3 days typically)
3. **Feedback addressed** (if any)
4. **Approval and merge**

### After Merge

- Your contribution will be credited in release notes
- Thank you for making the project better! 🎉

---

## Recognition

Contributors will be recognized in:
- Release notes
- CONTRIBUTORS.md file
- GitHub contributors page

Significant contributions may lead to:
- Maintainer status
- Special acknowledgment in documentation

---

## Questions?

- **General questions**: [Open a discussion](https://github.com/laiyenju/fintech-trends-analyst/discussions)
- **Bugs**: [Open an issue](https://github.com/laiyenju/fintech-trends-analyst/issues)
- **Security**: Email [security@example.com]

---

## Resources

- [Project README](README.md)
- [Architecture Documentation](docs/ARCHITECTURE.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [License](LICENSE)

---

**Thank you for contributing!** 🙏
