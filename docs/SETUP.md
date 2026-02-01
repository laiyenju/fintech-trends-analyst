# Setup Guide

Complete installation and configuration guide for the FinTech Trends Analyst system.

---

## Prerequisites

### Required

- **Python 3.8 or higher** ([Download](https://www.python.org/downloads/))
- **Claude Code CLI** ([Installation Guide](https://docs.claude.ai/claude-code))
- **Git** ([Download](https://git-scm.com/downloads))

### For PDF Generation

- **Pandoc 3.x+** ([Installation Guide](https://pandoc.org/installing.html))
- **LaTeX Distribution:**
  - **macOS**: `brew install basictex`
  - **Linux (Ubuntu/Debian)**: `sudo apt-get install texlive-latex-base texlive-fonts-recommended`
  - **Windows**: [MiKTeX](https://miktex.org/download)

### For Traditional Chinese (繁體中文) PDFs

- **Noto Sans CJK TC Font:**
  - **macOS**: `brew install font-noto-sans-cjk-tc`
  - **Linux**: `sudo apt-get install fonts-noto-cjk`
  - **Windows/Manual**: Download from [Google Fonts](https://fonts.google.com/noto/specimen/Noto+Sans+TC)

### Optional

- **Virtual environment tool** (venv, conda, or virtualenv)
- **Code editor** (VS Code, PyCharm, etc.)

---

## Installation Steps

### 1. Clone the Repository

```bash
# Via HTTPS
git clone https://github.com/laiyenju/fintech-trends-analyst.git

# Via SSH
git clone git@github.com:laiyenju/fintech-trends-analyst.git

# Navigate to directory
cd fintech-trends-analyst
```

### 2. Set Up Python Environment

**Option A: Using venv (recommended)**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

**Option B: Using conda**

```bash
# Create conda environment
conda create -n fintech-analyst python=3.11

# Activate environment
conda activate fintech-analyst
```

### 3. Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Verify installation
python -c "import feedparser; print('Dependencies installed successfully!')"
```

### 4. Verify Directory Structure

```bash
# Check that all directories exist
ls -la

# Should see:
# - data/          (JSON databases)
# - scripts/       (Python scripts)
# - sources/       (will be created on first run)
# - archive/       (will be created on first run)
# - templates/     (will be added later)
# - docs/          (documentation)
```

### 5. Verify Data Files

```bash
# Check data files exist
ls -la data/

# Should contain:
# - sources-database.json
# - companies-tracking.json
# - trends-index.json
```

### 6. Install Claude Code Agent

```bash
# Create agents directory if it doesn't exist
mkdir -p ~/.claude/agents

# Copy the agent file
cp ~/.claude/agents/fintech-trends-analyst.md ~/.claude/agents/

# Or if cloning from repo, it should already be there
ls ~/.claude/agents/fintech-trends-analyst.md
```

---

## First Run

### Test RSS Collector

```bash
# Navigate to scripts directory
cd scripts

# Run collector with default settings (last 14 days)
python rss_collector.py
```

**Expected output:**
```
🚀 Starting RSS collection from 14 sources...
📅 Collecting articles from last 14 days

📡 Collecting from techcrunch_fintech...
   ✅ Collected 23 articles from techcrunch_fintech
📡 Collecting from coindesk...
   ✅ Collected 45 articles from coindesk
📡 Collecting from american_banker...
   ✅ Collected 12 articles from american_banker
...
✨ Collection complete!
📊 Total articles collected: 127
💾 Saved to: ../sources/collected_articles_20250121_143022.json

📈 Articles by source:
   CoinDesk: 45 articles
   TechCrunch FinTech: 23 articles
   The Block: 18 articles
   ...
```

### Launch the Agent

```bash
# From any directory, launch Claude Code
claude-code

# In the Claude Code prompt:
> Launch the fintech-trends-analyst agent
```

**Or:**

```bash
# Direct command
claude-code -a fintech-trends-analyst
```

### Test Agent with Simple Query

```
> "Read the collected articles and give me a summary of the top 3 trends"
```

The agent should:
1. Read the collected articles
2. Load all databases
3. Classify articles by trend
4. Provide a summary

### Verify PDF Generation Tools

```bash
# Check if tools are installed
cd scripts
python generate_pdf.py --check
```

**Expected output:**
```
🔍 Checking required tools...

✅ pandoc 3.1.11
✅ LaTeX (pdflatex) installed

✅ All tools installed!
```

**If tools are missing**, follow the installation instructions from Prerequisites section above.

### Test Bilingual Newsletter Generation

**English Newsletter:**
```bash
claude-code
> "Generate a test newsletter in English from the collected articles"

# Agent will ask for language, select: 1
# Agent generates newsletter and saves to archive/YYYY-QX/edition_YYYY-MM_en.md
```

**Traditional Chinese Newsletter:**
```bash
> "Generate a test newsletter in Traditional Chinese"

# Agent will ask for language, select: 2
# Agent generates: archive/YYYY-QX/edition_YYYY-MM_zh-TW.md
```

### Test PDF Generation

```bash
cd scripts

# Test English PDF
python generate_pdf.py ../archive/2025-Q1/edition_2025-01_en.md

# Test Traditional Chinese PDF
python generate_pdf.py ../archive/2025-Q1/edition_2025-01_zh-TW.md

# Quick HTML preview (faster)
python generate_pdf.py ../archive/2025-Q1/edition_2025-01_en.md --preview
```

---

## Configuration

### Customizing Collection Period

Edit `scripts/rss_collector.py`:

```python
# Default: 14 days
collector.collect_all(max_age_days=14)

# For monthly collection:
collector.collect_all(max_age_days=30)

# For weekly:
collector.collect_all(max_age_days=7)
```

### Adding Your Own Sources

1. Open `data/sources-database.json`
2. Add a new source entry (see [CONTRIBUTING.md](../CONTRIBUTING.md) for format)
3. Test: `python scripts/rss_collector.py`

### Adding Your Own Companies

1. Open `data/companies-tracking.json`
2. Add company entry
3. Agent will automatically recognize in future articles

### Adjusting Regional Focus

Edit `data/trends-index.json`:

```json
{
  "primary_geographic_focus": "asia_pacific"  // Change to your region
}
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'feedparser'"

**Solution:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "Permission denied" when running scripts

**Solution:**
```bash
# Make script executable
chmod +x scripts/rss_collector.py

# Or run with python directly
python scripts/rss_collector.py
```

### Issue: RSS collector returns 0 articles

**Possible causes:**
1. **Internet connection issue** - Check connectivity
2. **RSS feeds changed** - Some sources may have updated URLs
3. **Filtering too aggressive** - Adjust `max_age_days`

**Debug:**
```bash
# Run with verbose mode (add to script)
python scripts/rss_collector.py --verbose
```

### Issue: Claude Code agent not found

**Solution:**
```bash
# Check agent file exists
ls ~/.claude/agents/fintech-trends-analyst.md

# If missing, copy from repo
cp path/to/fintech-trends-analyst.md ~/.claude/agents/
```

### Issue: JSON parse errors

**Solution:**
```bash
# Validate JSON files
python -m json.tool data/sources-database.json
python -m json.tool data/companies-tracking.json
python -m json.tool data/trends-index.json
```

### Issue: PDF generation fails - "pandoc: pdflatex not found"

**Solution:**
```bash
# macOS
brew install basictex

# Linux
sudo apt-get install texlive-latex-base

# Then test again
python scripts/generate_pdf.py --check
```

### Issue: Chinese characters not displaying in PDF

**Possible causes:**
1. **Missing CJK font** - Install Noto Sans CJK TC
2. **Wrong PDF engine** - Should use xelatex for Chinese (auto-detected)

**Solution:**
```bash
# macOS
brew install font-noto-sans-cjk-tc

# Linux
sudo apt-get install fonts-noto-cjk

# Test Chinese PDF generation
python scripts/generate_pdf.py test_zh-TW.md --language zh-TW
```

### Issue: PDF generation slow or hangs

**Solution:**
```bash
# Use HTML preview instead for quick checks
python scripts/generate_pdf.py newsletter.md --preview

# This generates HTML which is much faster
# Opens in browser automatically (macOS)
```

---

## Scheduled Collection (Optional)

### Using Cron (macOS/Linux)

```bash
# Edit crontab
crontab -e

# Add daily collection at 9 AM
0 9 * * * cd /path/to/fintech-trends-analyst/scripts && python rss_collector.py

# Add twice-daily collection (9 AM and 9 PM)
0 9,21 * * * cd /path/to/fintech-trends-analyst/scripts && python rss_collector.py
```

### Using Task Scheduler (Windows)

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (daily, time)
4. Action: Start a program
5. Program: `python`
6. Arguments: `C:\path\to\scripts\rss_collector.py`

---

## Next Steps

1. ✅ Installation complete
2. 📚 Read [Usage Guide](USAGE.md) for workflow examples
3. 🏗️ Read [Architecture](ARCHITECTURE.md) to understand the system
4. 🎨 Customize databases for your needs
5. 📰 Generate your first newsletter!

---

## Getting Help

- **Documentation**: Check [docs/](.) folder
- **Issues**: [GitHub Issues](https://github.com/laiyenju/fintech-trends-analyst/issues)
- **Discussions**: [GitHub Discussions](https://github.com/laiyenju/fintech-trends-analyst/discussions)

---

**Ready to start!** 🚀
