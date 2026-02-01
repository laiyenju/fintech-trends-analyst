# Publishing Templates Guide

Complete guide for using the Markdown and PDF newsletter templates.

---

## 📋 Overview

The FinTech Trends Analyst includes professional publishing templates in two formats:

- **Markdown** - Editable, version-controllable, platform-agnostic
- **PDF** - Professional, printable, shareable

Both formats follow the same structure for consistency.

---

## 📁 Template Files

```
templates/
├── newsletter_template.md         # English template
├── newsletter_template_zh-TW.md   # 繁體中文模板
├── example_newsletter.md          # English example
├── example_newsletter_zh-TW.md    # 繁體中文範例
├── pdf_config.yaml                # PDF config (English)
├── pdf_config_zh-TW.yaml          # PDF 設定（繁體中文）
├── language_config.json           # Language configuration
└── (generated files)              # Your actual newsletters
```

### 🌐 Bilingual Support

The system supports both **English** and **Traditional Chinese (繁體中文)**:

- **English (en)**: `newsletter_template.md`, `pdf_config.yaml`
- **繁體中文 (zh-TW)**: `newsletter_template_zh-TW.md`, `pdf_config_zh-TW.yaml`

**Language Selection:**
1. **Agent automatically asks** which language when generating newsletters
2. **PDF generator auto-detects** language from filename or content
3. **Manual selection** available via command line flag

---

## 🚀 Quick Start

### Option 1: Let the Agent Generate (Recommended)

```bash
# Launch Claude Code
claude-code

# In the session:
> "Generate newsletter from collected articles using the template"
```

The agent will:
1. Read collected articles
2. Analyze trends
3. Fill in the template
4. Save to `archive/YYYY-QX/edition_YYYY-MM.md`

### Option 2: Manual Creation

```bash
# Copy template
cp templates/newsletter_template.md archive/2025-Q1/edition_2025-01.md

# Edit with your content
# Replace {{ placeholders }} with actual content
```

---

## 📝 Template Structure

### Header Section

```markdown
# FinTech Trends Brief
**Edition {{ edition_number }} | {{ publication_date }}**
```

**Variables:**
- `edition_number`: e.g., "2025-01" (year-month format)
- `publication_date`: e.g., "January 21, 2025"

### Executive Summary

High-level overview of the period:
- 2-3 sentence summary
- 3 key highlights (bullet points)

### Trend Sections (5-8 trends)

Each trend includes:

```markdown
### N. {{ trend_title }}

**Status:** {{ trend_status }} | **Priority:** {{ trend_priority }} | **Regions:** {{ trend_regions }}

{{ trend_summary }}

**Key Developments:**
- {{ development_1 }}
- {{ development_2 }}
- {{ development_3 }}

**Companies Mentioned:** {{ companies }}

**Why It Matters:**
{{ impact_analysis }}

**What's Next:**
{{ forward_outlook }}

**Sources:** {{ sources_list }}
```

**Field Guide:**

| Field | Values | Example |
|-------|--------|---------|
| `trend_status` | Emerging, Accelerating, Mainstream, Plateauing, Declining | "Accelerating" |
| `trend_priority` | Very High, High, Medium, Low | "Very High" |
| `trend_regions` | Taiwan, Japan, Asia-Pacific, Global, etc. | "Asia-Pacific, Southeast Asia" |
| `trend_summary` | 1-2 paragraphs | Background and context |
| `companies` | Comma-separated list | "DBS, Grab, Cathay" |
| `sources_list` | Comma-separated | "The Asian Banker, TechCrunch" |

### Regional Spotlight

Brief (1-2 paragraph) summaries of:
- Taiwan developments
- Broader Asia-Pacific trends

### Company Mentions

Summary of most-mentioned companies with counts.

### Trend Lifecycle Updates

Quick lists of:
- Emerging trends (new this period)
- Accelerating trends (gaining momentum)
- Plateauing/declining trends

### Looking Ahead

1-2 paragraphs on what to watch for next period, plus watchlist (3-5 items).

### Methodology

Statistics on analysis:
- Total articles analyzed
- Number of sources
- Date range
- Primary sources list

---

## 🔄 Agent-Powered Workflow

### Step 1: Collect Articles

```bash
cd scripts
python rss_collector.py
```

### Step 2: Launch Agent for Analysis

```bash
claude-code
```

In Claude Code session:

```
> "I've collected articles and I'm ready to create this period's newsletter. Please:
  1. Read the latest collected_articles file
  2. Analyze and identify top 5-8 trends
  3. Generate newsletter using the template
  4. Save to archive/2025-Q1/"
```

### Step 3: Review and Edit

The agent will create a draft. You should:
- Review trend selection
- Verify company names and facts
- Adjust tone and emphasis
- Add any human insights

### Step 4: Generate PDF

```bash
cd scripts
python generate_pdf.py ../archive/2025-Q1/edition_2025-01.md
```

---

## 📄 PDF Generation

### Installation Requirements

**macOS:**
```bash
# Install Pandoc
brew install pandoc

# Install LaTeX (for PDF conversion)
brew install basictex
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install pandoc texlive-latex-base texlive-fonts-recommended
```

**Windows:**
- Download Pandoc: https://pandoc.org/installing.html
- Download MiKTeX: https://miktex.org/download

### Check Installation

```bash
python scripts/generate_pdf.py --check
```

Expected output:
```
🔍 Checking required tools...

✅ pandoc 3.1.11
✅ LaTeX (pdflatex) installed

✅ All tools installed!
```

### Generate PDF

**Basic usage (auto-detects language):**
```bash
python scripts/generate_pdf.py path/to/newsletter.md
```

**For English newsletters:**
```bash
python scripts/generate_pdf.py edition_2025-01_en.md
# Or explicitly specify:
python scripts/generate_pdf.py newsletter.md --language en
```

**For Traditional Chinese newsletters:**
```bash
python scripts/generate_pdf.py edition_2025-01_zh-TW.md
# Or explicitly specify:
python scripts/generate_pdf.py newsletter.md --language zh-TW
```

**With custom output path:**
```bash
python scripts/generate_pdf.py \
  archive/2025-Q1/edition_2025-01_zh-TW.md \
  -o exports/金融科技趨勢_2025-01.pdf
```

**Without configuration (minimal style):**
```bash
python scripts/generate_pdf.py newsletter.md --no-config
```

**Generate HTML preview (faster):**
```bash
python scripts/generate_pdf.py newsletter.md --preview
```

**Language auto-detection works by:**
1. Checking filename for `_zh-TW` or `_en` suffix
2. Analyzing content for Chinese characters
3. Defaulting to English if unclear

### PDF Configuration

Edit `templates/pdf_config.yaml` to customize:

```yaml
# Page setup
papersize: a4          # or letter
geometry:
  - margin=1in         # Adjust margins

# Fonts
fontsize: 11pt         # 10pt, 11pt, 12pt
mainfont: "Helvetica"  # Change font family

# Colors
colorlinks: true       # Colored links
linkcolor: blue        # Link color

# Header/Footer
# Customize in pdf_config.yaml
```

---

## 📐 Markdown Best Practices

### Formatting Tips

**Bold for emphasis:**
```markdown
**Key point**: This is important
```

**Lists for key points:**
```markdown
**Key Developments:**
- First development
- Second development
- Third development
```

**Links:**
```markdown
[Source Name](https://example.com)
```

**Inline code for technical terms:**
```markdown
The `embedded_finance` category shows...
```

### Content Guidelines

**Keep sections balanced:**
- Executive Summary: 150-200 words
- Each trend: 300-400 words
- Regional Spotlight: 100-150 words each

**Use active voice:**
- ✅ "DBS partnered with Grab"
- ❌ "A partnership was formed between DBS and Grab"

**Be specific:**
- ✅ "Transaction volume reached $250B, up 150% YoY"
- ❌ "Transaction volume increased significantly"

**Cite sources:**
Always include source attribution at end of each trend section.

---

## 🎨 Customization

### Modify Template Structure

Want different sections? Edit `newsletter_template.md`:

```markdown
# Add a new section
## 💡 Innovation Spotlight

{{ innovation_content }}
```

### Change PDF Styling

Edit `pdf_config.yaml`:

```yaml
# Professional style
geometry:
  - margin=1.5in
  - top=2in
fontsize: 12pt

# Compact style
geometry:
  - margin=0.75in
fontsize: 10pt
```

### Add Your Branding

**In template header:**
```markdown
# FinTech Trends Brief
**Edition {{ edition_number }} | {{ publication_date }}**
**By Your Name/Organization**

![Your Logo](path/to/logo.png)
```

**In PDF config:**
```yaml
header-includes: |
  \usepackage{graphicx}
  \fancyhead[L]{\includegraphics[height=1cm]{logo.png}}
```

---

## 🔧 Troubleshooting

### Issue: PDF Generation Fails

**Error: "pandoc: pdflatex not found"**

**Solution:**
```bash
# macOS
brew install basictex

# Linux
sudo apt-get install texlive-latex-base

# Then retry
python scripts/generate_pdf.py newsletter.md
```

### Issue: Unicode Characters Not Displaying

**Solution:** Use XeLaTeX engine instead:

Edit `scripts/generate_pdf.py` line with `--pdf-engine`:
```python
"--pdf-engine=xelatex"  # instead of pdflatex
```

### Issue: Template Placeholders Not Replaced

The agent fills in placeholders. If using manually:

**Find all placeholders:**
```bash
grep -o '{{[^}]*}}' newsletter.md
```

**Replace with your content:**
Use find-and-replace in your editor, or ask the agent:
```
> "Fill in the template placeholders with content from analyzed articles"
```

---

## 📚 Examples

### Example 1: Full Newsletter

See `templates/example_newsletter.md` for a complete example with real content.

### Example 2: Minimal Brief

For a quick brief (3 trends instead of 5):

```markdown
# FinTech Trends Brief - Quick Update
**{{ date }}**

## Top 3 Trends

### 1. {{ trend_1 }}
{{ summary_1 }}

### 2. {{ trend_2 }}
{{ summary_2 }}

### 3. {{ trend_3 }}
{{ summary_3 }}
```

### Example 3: Regional Focus Newsletter

Create Taiwan-only edition:

```markdown
# Taiwan FinTech Trends
**{{ date }}**

## Regulatory Updates
{{ taiwan_regulatory }}

## Company Developments
{{ taiwan_companies }}

## Market Analysis
{{ taiwan_market }}
```

---

## 🚀 Advanced Usage

### Automated PDF Generation in Workflow

Add to your workflow script:

```bash
#!/bin/bash
# collect_and_publish.sh

# Step 1: Collect articles
python scripts/rss_collector.py

# Step 2: Generate newsletter (with agent)
# (Interactive Claude Code session)

# Step 3: Auto-generate PDF
latest_md=$(ls -t archive/2025-Q1/*.md | head -1)
python scripts/generate_pdf.py "$latest_md"

echo "Newsletter ready: ${latest_md%.md}.pdf"
```

### Batch PDF Generation

Generate PDFs for all newsletters:

```bash
for md in archive/2025-Q1/*.md; do
    python scripts/generate_pdf.py "$md"
done
```

### Custom Styling Presets

Create multiple PDF configs:

```bash
templates/
├── pdf_config.yaml           # Default
├── pdf_config_compact.yaml   # Compact version
├── pdf_config_print.yaml     # Print-friendly
```

Use specific config:
```bash
# Edit generate_pdf.py to accept --config parameter
python scripts/generate_pdf.py newsletter.md --config pdf_config_print.yaml
```

---

## 📧 Distribution

### Email Newsletter

Copy Markdown content directly into:
- Substack editor (Markdown supported)
- Ghost blog (Markdown native)
- Newsletter platforms with Markdown support

### PDF Distribution

```bash
# Email as attachment
# Upload to Google Drive / Dropbox
# Share via company intranet
# Archive on website
```

### Version Control

```bash
# Track newsletter history in Git
git add archive/2025-Q1/edition_2025-01.md
git commit -m "Newsletter 2025-01: Embedded finance trends"
git push
```

---

## 🎯 Tips for Quality Newsletters

1. **Consistency** - Publish on same schedule (biweekly/monthly)
2. **Focus** - Stick to 5-8 top trends; more is overwhelming
3. **Context** - Always explain "why it matters"
4. **Forward-looking** - Include "what's next" predictions
5. **Sources** - Always cite your sources for credibility
6. **Proofread** - Review before PDF generation
7. **Feedback** - Ask readers what they want to see

---

**Questions?** See [GitHub Issues](https://github.com/laiyenju/fintech-trends-analyst/issues)
