# System Architecture

> **Deep dive into the FinTech Trends Analyst system design and component interactions**

---

## Table of Contents

- [Overview](#overview)
- [Design Principles](#design-principles)
- [System Components](#system-components)
- [Data Flow](#data-flow)
- [Agent Intelligence](#agent-intelligence)
- [Scalability](#scalability)

---

## Overview

The FinTech Trends Analyst is built on a **layered architecture** that separates:

1. **Data Layer** - Structured knowledge storage
2. **Collection Layer** - Automated news gathering
3. **Intelligence Layer** - AI-powered analysis (the Agent)
4. **Output Layer** - Multi-format publishing

```
┌─────────────────────────────────────────────────────┐
│                  OUTPUT LAYER                        │
│         (Templates, Publishing, Formats)             │
└──────────────────┬──────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│              INTELLIGENCE LAYER                      │
│        (Claude Agent - Pattern Recognition)          │
└──────────┬──────────────────┬───────────────────────┘
           │                  │
┌──────────▼────────┐  ┌─────▼─────────────────────┐
│ COLLECTION LAYER  │  │      DATA LAYER            │
│  (RSS Collector)  │  │ • Sources DB               │
│                   │  │ • Companies DB             │
│                   │  │ • Trends Index             │
│                   │  │ • Historical Archive       │
└───────────────────┘  └────────────────────────────┘
```

---

## Design Principles

### 1. **Separation of Concerns**

Each component has a single, well-defined responsibility:

- **Sources DB**: Knows *where* to get news
- **Companies DB**: Knows *who* matters in FinTech
- **Trends Index**: Knows *what* categories exist
- **RSS Collector**: Knows *how* to fetch articles
- **Agent**: Knows *why* things matter (intelligence)

### 2. **Data-Driven Intelligence**

The agent is "smart" because it has access to rich structured data:

```
Agent Intelligence = Base AI Model + Structured Knowledge
```

Without the databases, the agent would just be general AI.
With the databases, the agent becomes a FinTech specialist.

### 3. **Cumulative Learning**

The system improves over time:

- **Article collection** → Builds historical corpus
- **Trend analysis** → Identifies patterns
- **Company mentions** → Tracks influence
- **Newsletter editions** → Creates reference material

Each cycle adds value to the next.

### 4. **Human-in-the-Loop**

The agent assists but doesn't replace human judgment:

```
Agent Role: Research assistant + Pattern detector + Draft writer
Human Role: Strategic direction + Editorial judgment + Final approval
```

---

## System Components

### Component 1: Sources Database

**File**: `data/sources-database.json`

**Purpose**: Central registry of all FinTech news sources

**Schema**:
```json
{
  "sources": {
    "source_id": {
      "name": "Display name",
      "type": "news_site | newsletter | trade_publication | research_institution",
      "url": "Homepage URL",
      "rss_feed": "RSS feed URL or null",
      "credibility_score": 0-10,
      "update_frequency": "daily | weekly | monthly",
      "geographic_focus": "Region",
      "specialty": ["topic1", "topic2"],
      "last_checked": "ISO datetime",
      "status": "active | inactive",
      "region": "asia_pacific | global | etc"
    }
  },
  "regulatory_sources": {
    // Same structure for regulatory bodies
  },
  "metadata": {
    "total_sources": 32,
    "sources_with_rss": 14,
    // ...
  }
}
```

**Usage by Agent**:
- Query sources by region: "Show me all Asia-Pacific sources"
- Filter by type: "Get only newsletters with RSS feeds"
- Weight by credibility: "Prioritize articles from score > 8.0"
- Update tracking: "Record last collection timestamp"

---

### Component 2: Companies Tracking

**File**: `data/companies-tracking.json`

**Purpose**: Entity recognition database for FinTech companies

**Schema**:
```json
{
  "companies": {
    "company_id": {
      "name": "Company Name (English + Local)",
      "category": "payments | digital_banking | insurtech | etc",
      "region": "taiwan | japan | us | etc",
      "tracking_reason": "market_leader | unicorn | innovation_leader",
      "type": "fintech | traditional_bank | conglomerate",
      "specialty": ["specific_areas"],
      "mentions": [
        {
          "date": "ISO datetime",
          "source": "source_id",
          "article_title": "...",
          "context": "..."
        }
      ],
      "status": "active | acquired | defunct"
    }
  },
  "watch_list": {
    "emerging_taiwan": ["company1", "company2"],
    "acquisition_targets": [...]
  }
}
```

**Usage by Agent**:
- Entity extraction: "Cathay Financial mentioned → tag as traditional_banking, taiwan"
- Context enrichment: "Stripe = payments + embedded_finance + us market_leader"
- Mention tracking: "Add this article to Stripe's mention history"
- Trend association: "5 super_app companies mentioned → strong trend signal"

---

### Component 3: Trends Index

**File**: `data/trends-index.json`

**Purpose**: Taxonomy and lifecycle tracking for FinTech trends

**Schema**:
```json
{
  "primary_geographic_focus": "asia_pacific",
  "categories": {
    "category_id": {
      "name": "Display name",
      "description": "What this category covers",
      "subcategories": ["sub1", "sub2"],
      "priority": "very_high | high | medium | low",
      "regional_relevance": {
        "region": "relevance_level"
      }
    }
  },
  "geographic_regions": {
    "taiwan": {
      "importance": "primary | high | medium",
      "key_trends": ["trend1", "trend2"],
      "key_players": ["company1", "company2"],
      "regulatory_bodies": ["regulator1"]
    }
  },
  "trend_lifecycle_stages": {
    "emerging": {
      "description": "...",
      "monitoring_frequency": "weekly"
    }
  },
  "impact_assessment_framework": {
    "consumers": ["criteria1", "criteria2"],
    "startups": [...],
    "incumbents": [...],
    "regulators": [...],
    "investors": [...]
  }
}
```

**Usage by Agent**:
- Classification: "Article about embedded payments → embedded_finance category"
- Prioritization: "embedded_finance = very_high priority → lead story"
- Regional filtering: "Focus on Taiwan relevance → boost Taiwan companies"
- Lifecycle assessment: "Trend appears in 15 articles → accelerating stage"
- Impact analysis: "Assess impact on consumers, startups, incumbents"

---

### Component 4: RSS Collector

**File**: `scripts/rss_collector.py`

**Purpose**: Automated article collection from RSS feeds

**Key Functions**:

```python
class RSSCollector:
    def collect_from_feed(source_id, feed_url, max_age_days=14)
        # Fetch RSS feed
        # Parse entries
        # Filter by date (last 14 days default)
        # Validate articles (remove jobs, events)
        # Return structured articles

    def collect_all(max_age_days=14, delay=1.0)
        # Iterate through all sources with RSS
        # Collect from each (with polite delay)
        # Deduplicate by URL hash
        # Save to timestamped JSON file
        # Update sources DB with last_checked
```

**Output Format**:
```json
{
  "collection_date": "2025-01-21T14:30:00",
  "total_articles": 127,
  "sources_checked": 14,
  "articles": [
    {
      "id": "md5_hash_of_url",
      "title": "Article title",
      "url": "https://...",
      "published": "2025-01-20T10:00:00",
      "summary": "...",
      "source_id": "techcrunch_fintech",
      "source_name": "TechCrunch FinTech",
      "collected_at": "2025-01-21T14:30:15",
      "tags": [],
      "analyzed": false,
      "trend_category": null
    }
  ]
}
```

**Filtering Logic**:
- ✅ Include: News articles, analysis, reports from last 14 days
- ❌ Exclude: Job postings, events, webinars, podcasts, videos, press releases
- ✅ Only collect from: `news_site`, `newsletter`, `trade_publication`, `specialized_news`
- ❌ Skip: Research institutions, consulting firms, VCs (collected manually)

---

### Component 5: The Agent

**Location**: `~/.claude/agents/fintech-trends-analyst.md`

**Purpose**: AI-powered intelligence layer that orchestrates everything

**Agent Capabilities**:

1. **Read all data sources**
   - Load sources-database.json
   - Load companies-tracking.json
   - Load trends-index.json
   - Read collected articles

2. **Pattern recognition**
   - Identify which articles mention which companies
   - Classify articles into trend categories
   - Detect signal vs noise (multiple independent sources = strong signal)
   - Track trend momentum (emerging vs accelerating vs declining)

3. **Contextual analysis**
   - "Why does this matter?" - Impact assessment
   - "Who cares?" - Stakeholder relevance
   - "What's next?" - Forward-looking insights
   - "How does this fit?" - Connection to larger patterns

4. **Historical memory**
   - Reference past newsletters
   - Compare current trends to historical data
   - Track trend evolution
   - Avoid repetition

5. **Editorial judgment**
   - Rank trends by importance
   - Select 5-8 top trends for newsletter
   - Write headlines and summaries
   - Structure narrative flow

**Agent Workflow**:

```
1. INGEST
   ├─ Read collected_articles_*.json
   ├─ Load all databases
   └─ Check historical archive

2. CLASSIFY
   ├─ For each article:
   │  ├─ Extract company mentions
   │  ├─ Assign trend category
   │  ├─ Calculate regional relevance
   │  └─ Store analysis

3. SYNTHESIZE
   ├─ Group articles by trend
   ├─ Count mentions (signal strength)
   ├─ Identify patterns across sources
   ├─ Rank by priority × mentions × regional_relevance

4. ANALYZE
   ├─ For top 5-8 trends:
   │  ├─ Summarize key developments
   │  ├─ List company mentions
   │  ├─ Assess lifecycle stage
   │  ├─ Evaluate impact
   │  └─ Provide forward-looking insights

5. GENERATE
   ├─ Draft newsletter structure
   ├─ Write trend sections
   ├─ Add metadata and sources
   ├─ Format for template
   └─ Save to archive

6. UPDATE
   ├─ Update companies-tracking with mentions
   ├─ Update trends-index with metadata
   └─ Timestamp everything
```

---

## Data Flow

### Collection Flow

```
RSS Feeds (14 sources)
    │
    ├─► [RSS Collector] ──────► Filters
    │         │                    │
    │         │                    ├─ Remove jobs
    │         │                    ├─ Remove events
    │         │                    ├─ Remove old articles
    │         │                    └─ Validate content
    │         │
    │         ▼
    │   collected_articles_TIMESTAMP.json
    │         │
    │         ├─ id (hash)
    │         ├─ title
    │         ├─ url
    │         ├─ published
    │         ├─ summary
    │         ├─ source_id
    │         └─ analyzed: false
    │
    └─► sources-database.json (update last_checked)
```

### Analysis Flow

```
collected_articles.json
    │
    ▼
[Agent Reads Article]
    │
    ├─► Query companies-tracking.json
    │   └─ "Does article mention any tracked companies?"
    │       ├─ Yes → Tag article with company_id
    │       └─ No → Note as general industry news
    │
    ├─► Query trends-index.json
    │   └─ "Which trend category does this fit?"
    │       └─ Assign category based on keywords + context
    │
    ├─► Query sources-database.json
    │   └─ "What's the source credibility?"
    │       └─ Weight article by credibility_score
    │
    └─► Calculate regional_relevance
        └─ Match article geography to primary_geographic_focus

[Agent Synthesizes]
    │
    ├─ Group articles by trend_category
    ├─ Count mentions per category (signal strength)
    ├─ Rank by: priority × mentions × regional_relevance
    └─ Select top 5-8 trends

[Agent Generates Brief]
    │
    └─► Output:
        ├─ Markdown brief
        ├─ Update companies-tracking (add mentions)
        ├─ Update trends-index (metadata)
        └─ Save to archive/YYYY-QX/
```

---

## Agent Intelligence

### How the Agent Becomes a FinTech Expert

**Base Claude Model**:
- General knowledge cutoff: January 2025
- Understands FinTech concepts broadly
- Can analyze text and identify patterns

**+ Structured Databases**:
- Sources DB → Knows which outlets are credible for which topics
- Companies DB → Recognizes 113 key players instantly
- Trends Index → Has taxonomy of current FinTech landscape

**+ Historical Archive**:
- Past newsletters → Understands what's been covered
- Trend evolution → Sees patterns over time
- Mention history → Tracks company momentum

**= Specialized FinTech Analyst**

### Example: Agent Decision Making

**Scenario**: Article titled "DBS Partners with Grab for Embedded Lending"

**Agent's Internal Process**:

```
1. Company Recognition
   - "DBS" → companies-tracking: singapore, traditional_banking, innovation_leader
   - "Grab" → companies-tracking: southeast_asia, super_app, public_company

2. Trend Classification
   - "embedded lending" → trends-index: embedded_finance category
   - Priority: very_high
   - Regional relevance for asia_pacific: very_high

3. Source Credibility
   - Source: "Asian Banker" → credibility_score: 8.5
   - Type: trade_publication → trusted

4. Regional Context
   - Singapore + Southeast Asia = Primary focus region
   - Taiwan relevance: Medium (similar market dynamics)

5. Historical Context
   - Check archive: "embedded_finance" appeared in last 3 newsletters
   - Lifecycle stage: accelerating
   - This represents continuation of established trend

6. Decision
   - HIGH PRIORITY for newsletter
   - Add to "Embedded Finance" section
   - Note DBS + Grab partnership (2 tracked companies)
   - Connect to regional super app trend
   - Forward-looking: "Watch for similar partnerships in Taiwan market"
```

**Output in Newsletter**:
> **Embedded Finance Expansion in Southeast Asia**
>
> DBS Bank (Singapore) partnered with Grab to launch embedded lending services, marking another major move by traditional banks into platform ecosystems. This continues the accelerating trend of banking-as-a-service integration with super apps across Asia-Pacific. Taiwan market observers should monitor whether local banks (Cathay, CTBC) pursue similar partnerships with LINE or other platforms.
>
> *Source: The Asian Banker*

---

## Bilingual Publishing Architecture

### Language Support System

The system supports **English** and **Traditional Chinese (繁體中文)** through a comprehensive multilingual architecture:

```
┌──────────────────────────────────────────────┐
│        Agent Analysis (Language-Agnostic)    │
│   Trend Ranking, Company Tracking, etc.     │
└────────────────┬─────────────────────────────┘
                 │
                 ▼
         ┌───────────────┐
         │ Language       │
         │ Selection      │
         └───┬───────┬───┘
             │       │
      ┌──────▼──┐ ┌─▼──────┐
      │ English │ │繁體中文  │
      └────┬────┘ └───┬────┘
           │          │
    ┌──────▼───┐  ┌──▼─────┐
    │template  │  │template│
    │   .md    │  │_zh-TW  │
    └────┬─────┘  └───┬────┘
         │            │
    ┌────▼─────┐  ┌──▼──────┐
    │pdflatex  │  │xelatex  │
    │(standard)│  │(CJK)    │
    └────┬─────┘  └───┬─────┘
         │            │
    ┌────▼─────┐  ┌──▼──────┐
    │PDF (EN)  │  │PDF(中文) │
    └──────────┘  └─────────┘
```

### Component Details

**1. Language Configuration** (`templates/language_config.json`)
- Defines supported languages and their properties
- Maps terminology (emerging → 新興, accelerating → 加速成長, etc.)
- Specifies template files and PDF configs for each language

**2. Template System**
- **English**: `newsletter_template.md` + `pdf_config.yaml`
- **繁體中文**: `newsletter_template_zh-TW.md` + `pdf_config_zh-TW.yaml`
- Parallel structure, localized terminology
- Same placeholders (`{{ variable }}`) across both languages

**3. PDF Generation** (`scripts/generate_pdf.py`)

**Language Auto-Detection**:
```python
def detect_language(markdown_file):
    # 1. Check filename pattern
    if '_zh-TW' in filename: return 'zh-TW'
    if '_en' in filename: return 'en'

    # 2. Count Chinese characters in content
    chinese_chars = count('\u4e00' <= char <= '\u9fff')
    if chinese_chars > 20: return 'zh-TW'

    # 3. Default to English
    return 'en'
```

**Engine Selection**:
- **English**: Uses `pdflatex` with standard fonts (Helvetica, etc.)
- **繁體中文**: Uses `xelatex` for better Unicode/CJK support
  - Requires: Noto Sans CJK TC font
  - Alternative fonts: Microsoft JhengHei, PingFang TC

**4. Agent Workflow**

The agent follows this bilingual workflow:

```
1. User Request: "Generate newsletter"
2. Agent: "Which language? 1. English 2. 繁體中文"
3. User selects: 1 or 2
4. Agent loads appropriate language_config
5. Analysis proceeds (language-agnostic):
   - Trend ranking
   - Company mentions
   - Regional relevance
6. Template filling (language-specific):
   - Loads newsletter_template[_zh-TW].md
   - Uses terminology from language_config
   - Formats dates appropriately
7. Saves: edition_YYYY-MM_{en|zh-TW}.md
8. Informs user of PDF command
```

### Why This Architecture?

**Separation of Analysis and Presentation**:
- Core intelligence (trend ranking, credibility scoring) is language-independent
- Only the final presentation layer is localized
- Same analytical rigor regardless of output language

**Maintainability**:
- Single source of truth for terminology in `language_config.json`
- Template changes apply to structure, not language-specific content
- Agent instructions work for both languages

**Extensibility**:
- Adding Simplified Chinese (简体中文): Add template + PDF config + language_config entry
- Adding Japanese: Same pattern
- No agent logic changes needed

---

## Scalability

### Current Capacity

- **Sources**: 32 configured, 14 with RSS
- **Articles/collection**: ~100-150 per run
- **Companies tracked**: 113
- **Processing time**: 2-3 minutes for collection, 5-10 minutes for agent analysis

### Scaling Strategies

**To add more sources**:
1. Add to sources-database.json
2. If RSS available → automatic collection
3. If no RSS → manual addition to collected articles

**To track more companies**:
1. Add to companies-tracking.json
2. Agent will automatically recognize in future articles

**To add trend categories**:
1. Expand trends-index.json categories
2. Update agent instructions if needed

**Performance considerations**:
- RSS collection: O(n) where n = number of sources
- Agent analysis: O(m) where m = number of articles
- Currently: Linear scaling up to ~500 articles/analysis

---

## Future Architecture Enhancements

### v1.1 (Q2 2025)
- Real-time monitoring with webhooks
- Sentiment analysis integration
- Automated company mention extraction with NER

### v2.0 (Q3 2025)
- Graph database for relationship mapping
- Predictive trend modeling
- Multi-user collaboration features
- API for programmatic access

---

**Questions?** See [GitHub Issues](https://github.com/laiyenju/fintech-trends-analyst/issues)
