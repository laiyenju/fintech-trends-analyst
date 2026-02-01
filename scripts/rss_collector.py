#!/usr/bin/env python3
"""
RSS Feed Collector for FinTech News Sources
Collects articles from RSS feeds defined in sources-database.json

COLLECTS FROM:
- News sites (TechCrunch, CoinDesk, American Banker, etc.)
- Trade publications (Finextra, Banking Dive, etc.)
- Industry news sites (PYMNTS, The Block, etc.)
- Newsletters (Fintech Brainfood, Blocktrend, The Generalist, etc.)
- Specialized newsletters (specialized coverage areas)

EXCLUDES:
- Research institutions (need manual download)
- Consulting firms (reports not via RSS)
- VC research (blog posts usually infrequent)
- Regulatory bodies (announcements not via RSS typically)
"""

import json
import feedparser
import hashlib
from datetime import datetime, timedelta
from pathlib import Path
import time

class RSSCollector:
    def __init__(self, data_dir="../data", output_dir="../sources"):
        self.data_dir = Path(data_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Load sources database
        with open(self.data_dir / "sources-database.json", 'r') as f:
            self.sources_db = json.load(f)

    def generate_article_id(self, url):
        """Generate unique ID for article based on URL"""
        return hashlib.md5(url.encode()).hexdigest()

    def is_valid_article(self, entry):
        """Filter out non-article content (jobs, events, press releases, etc.)"""
        title = entry.get('title', '').lower()

        # Exclude patterns
        exclude_patterns = [
            'job opening', 'we are hiring', 'job posting', 'career',
            'event:', 'webinar:', 'conference:',
            'podcast:', 'video:',
            'press release:',
            'advertisement',
        ]

        # Check if title contains exclude patterns
        for pattern in exclude_patterns:
            if pattern in title:
                return False

        # Must have a link
        if not entry.get('link'):
            return False

        # Must have some title content
        if len(title) < 10:
            return False

        return True

    def collect_from_feed(self, source_id, feed_url, max_age_days=14):
        """Collect articles from a single RSS feed"""
        print(f"📡 Collecting from {source_id}...")

        try:
            feed = feedparser.parse(feed_url)
            articles = []
            cutoff_date = datetime.now() - timedelta(days=max_age_days)

            for entry in feed.entries:
                # Parse publication date
                pub_date = None
                if hasattr(entry, 'published_parsed') and entry.published_parsed:
                    pub_date = datetime(*entry.published_parsed[:6])
                elif hasattr(entry, 'updated_parsed') and entry.updated_parsed:
                    pub_date = datetime(*entry.updated_parsed[:6])

                # Skip old articles
                if pub_date and pub_date < cutoff_date:
                    continue

                article = {
                    "id": self.generate_article_id(entry.link),
                    "title": entry.get('title', 'No title'),
                    "url": entry.link,
                    "published": pub_date.isoformat() if pub_date else None,
                    "summary": entry.get('summary', entry.get('description', '')),
                    "source_id": source_id,
                    "source_name": self.sources_db['sources'][source_id]['name'],
                    "collected_at": datetime.now().isoformat(),
                    "tags": entry.get('tags', []),
                    "analyzed": False,
                    "trend_category": None
                }

                articles.append(article)

            print(f"   ✅ Collected {len(articles)} articles from {source_id}")
            return articles

        except Exception as e:
            print(f"   ❌ Error collecting from {source_id}: {str(e)}")
            return []

    def collect_all(self, max_age_days=14, delay_between_requests=1.0):
        """Collect from all sources with RSS feeds (blogs, news, newsletters only)"""
        all_articles = []

        # Only collect from content-producing sources (not research institutions, consulting, etc.)
        content_source_types = {
            'news_site',
            'trade_publication',
            'industry_news',
            'specialized_news',
            'newsletter',
            'specialized_newsletter'
        }

        sources_with_feeds = {
            sid: source for sid, source in self.sources_db['sources'].items()
            if source.get('rss_feed')
            and source.get('status') == 'active'
            and source.get('type') in content_source_types
        }

        print(f"\n🚀 Starting RSS collection from {len(sources_with_feeds)} sources...")
        print(f"📅 Collecting articles from last {max_age_days} days\n")

        for source_id, source_info in sources_with_feeds.items():
            articles = self.collect_from_feed(
                source_id,
                source_info['rss_feed'],
                max_age_days
            )
            all_articles.extend(articles)

            # Update last checked timestamp
            source_info['last_checked'] = datetime.now().isoformat()

            # Be polite to servers
            time.sleep(delay_between_requests)

        # Save collected articles
        output_file = self.output_dir / f"collected_articles_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump({
                "collection_date": datetime.now().isoformat(),
                "total_articles": len(all_articles),
                "sources_checked": len(sources_with_feeds),
                "articles": all_articles
            }, f, indent=2, ensure_ascii=False)

        # Update sources database with last_checked timestamps
        with open(self.data_dir / "sources-database.json", 'w', encoding='utf-8') as f:
            json.dump(self.sources_db, f, indent=2, ensure_ascii=False)

        print(f"\n✨ Collection complete!")
        print(f"📊 Total articles collected: {len(all_articles)}")
        print(f"💾 Saved to: {output_file}")

        return all_articles

def main():
    collector = RSSCollector()
    articles = collector.collect_all(max_age_days=14, delay_between_requests=1.0)

    # Print summary by source
    source_counts = {}
    for article in articles:
        source_name = article['source_name']
        source_counts[source_name] = source_counts.get(source_name, 0) + 1

    print("\n📈 Articles by source:")
    for source, count in sorted(source_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"   {source}: {count} articles")

if __name__ == "__main__":
    main()
