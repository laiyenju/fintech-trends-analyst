# Personalization Checklist

Before publishing to GitHub, update these placeholders with your actual information:

## Required Updates

### 1. GitHub Username

Replace `yourusername` with your GitHub username in these files:

- [ ] `README.md` (line ~146: clone command)
- [ ] `README.md` (line ~396: Issues link)
- [ ] `README.md` (line ~397: Discussions link)
- [ ] `docs/SETUP.md` (lines 28, 31: clone commands)
- [ ] `docs/SETUP.md` (lines 322-323: Issues and Discussions links)
- [ ] `docs/ARCHITECTURE.md` (line 558: Issues link)
- [ ] `docs/TEMPLATES_GUIDE.md` (line 591: Issues link)
- [ ] `CONTRIBUTING.md` (Issues and Discussions links)

**Find and replace:**
```bash
# From project root
grep -r "yourusername" --include="*.md" .
```

### 2. Repository Description (GitHub Web Interface)

When creating the repository on GitHub, use this description:
```
AI-Powered Bilingual FinTech Intelligence System for Newsletter Creation & Trend Analysis (English/繁體中文)
```

### 3. Repository Topics (GitHub Web Interface)

Add these topics to your repository:
- `fintech`
- `newsletter`
- `trends-analysis`
- `claude-code`
- `ai-agent`
- `bilingual`
- `traditional-chinese`
- `rss`
- `asia-pacific`
- `taiwan`

## Optional Updates

### License Author Name

- [ ] `LICENSE` - Line 3: Replace `[Your Name / Fubon Think Tank]` with your name/organization

**Current:**
```
Copyright (c) 2025 [Your Name / Fubon Think Tank]
```

**Update to (choose one):**
```
Copyright (c) 2025 Your Name
# or
Copyright (c) 2025 Your Organization Name
# or
Copyright (c) 2025 Fubon Think Tank
```

### Contact Information (Optional)

If you want to add personal contact information:

- [ ] `README.md` - Contact section (currently only has GitHub Issues/Discussions)

**Optional additions:**
- Email address
- Twitter/X handle
- LinkedIn profile
- Personal website

## What NOT to Change

✅ **Keep these as-is:**
- All technical file paths and directory names
- JSON database schemas and structures
- Python script names and code
- Template placeholders (those are for newsletter generation)
- Agent configuration file path `~/.claude/agents/fintech-trends-analyst.md`

## Verification Commands

After making changes, verify placeholders are updated:

```bash
# Check for remaining yourusername references
grep -r "yourusername" --include="*.md" .

# Check for email placeholders
grep -r "your.email\|@yourhandle" --include="*.md" .

# Check for name placeholders
grep -r "\[Your Name\]" --include="*.md" .
```

Expected result: Only this checklist file should contain placeholders.

## After Personalization

Once you've updated all placeholders:

1. Delete this file: `rm PERSONALIZATION_CHECKLIST.md`
2. Review: `git diff` to see all changes
3. Proceed with: `GITHUB_CHECKLIST.md` for publication steps

---

**Status:** ⏳ Awaiting personalization
**Delete this file after completing all updates**
