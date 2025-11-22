"""twitter_scraper_no_api.py
Educational tweet scraper WITHOUT official API using snscrape.

Features:
- Query by keyword / phrase
- Date range filtering
- Limit number of tweets
- Outputs JSONL + CSV with optional sentiment + theme tagging (same vocabulary)

Install dependency:
    pip install snscrape vaderSentiment

Disclaimer: Use responsibly. Scraping at scale may violate platform terms. Limit volumes and cache results for academic analysis.
"""
from __future__ import annotations
import argparse, json, sys, datetime as dt
from pathlib import Path
from typing import List, Dict, Any

try:
    import snscrape.modules.twitter as sntwitter
except ImportError:
    print('snscrape not installed. Install with: pip install snscrape', file=sys.stderr)
    sys.exit(1)

try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    VADER_AVAILABLE = True
except ImportError:
    VADER_AVAILABLE = False

THEME_KEYWORDS = {
    'Empowerment': ['empower', 'empowering', 'strong', 'confident', 'bold', 'fearless', 'independent', 'powerful', 'queen', 'slay', 'liberation', 'freedom'],
    'Objectification': ['sexy', 'hot', 'body', 'curves', 'figure', 'objectify', 'sexual', 'bikini', 'looks', 'physique'],
    'Controversy': ['controversy', 'boycott', 'ban', 'banned', 'outrage', 'protest', 'offensive', 'vulgar', 'obscene', 'pathaan', 'saffron', 'bhagwa', 'hindu', 'muslim']
}

def detect_themes(text: str):
    tl = text.lower()
    return [k for k, words in THEME_KEYWORDS.items() if any(w in tl for w in words)]

def sentiment_label(analyzer, text: str):
    s = analyzer.polarity_scores(text)['compound']
    if s >= 0.05:
        return 'Positive'
    if s <= -0.05:
        return 'Negative'
    return 'Neutral'

def build_query(keyword: str, since: str | None, until: str | None, lang: str | None):
    q = keyword
    if since:
        q += f' since:{since}'
    if until:
        q += f' until:{until}'
    if lang:
        q += f' lang:{lang}'
    return q

def scrape(query: str, limit: int):
    tweets = []
    scraper = sntwitter.TwitterSearchScraper(query)
    for i, tweet in enumerate(scraper.get_items()):
        if i >= limit:
            break
        tweets.append(tweet)
    return tweets

def enrich(tweets, with_sentiment: bool):
    analyzer = SentimentIntensityAnalyzer() if (with_sentiment and VADER_AVAILABLE) else None
    enriched = []
    for t in tweets:
        text = t.content
        enriched.append({
            'id': t.id,
            'date': t.date.isoformat(),
            'user': getattr(t.user, 'username', 'unknown'),
            'text': text,
            'reply_count': t.replyCount,
            'retweet_count': t.retweetCount,
            'like_count': t.likeCount,
            'sentiment': sentiment_label(analyzer, text) if analyzer else None,
            'themes': ','.join(detect_themes(text)) or ''
        })
    return enriched

def write_outputs(base: Path, enriched):
    jsonl = base.with_suffix('.jsonl')
    csv_path = base.with_suffix('.csv')
    import json, csv
    with jsonl.open('w', encoding='utf-8') as f:
        for row in enriched:
            f.write(json.dumps(row, ensure_ascii=False)+'\n')
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(enriched[0].keys()))
        writer.writeheader()
        writer.writerows(enriched)
    print(f"Wrote {len(enriched)} tweets -> {jsonl.name}, {csv_path.name}")

def summarize(enriched):
    total = len(enriched)
    sentiments = {}
    themes = {}
    for r in enriched:
        s = r.get('sentiment')
        if s:
            sentiments[s] = sentiments.get(s,0)+1
        for t in (r.get('themes','') or '').split(','):
            if t:
                themes[t] = themes.get(t,0)+1
    print('\nSUMMARY (Tweets)')
    for k,v in sentiments.items():
        print(f"{k:8s}: {v:5d} ({v/total*100:5.1f}%)")
    for k,v in themes.items():
        print(f"Theme {k:12s}: {v:5d} ({v/total*100:5.2f}%)")

def main():
    ap = argparse.ArgumentParser(description='Educational Twitter scraper (no official API).')
    ap.add_argument('keyword', help='Search phrase (quote for multi-word)')
    ap.add_argument('--since', help='Start date YYYY-MM-DD')
    ap.add_argument('--until', help='End date YYYY-MM-DD (exclusive)')
    ap.add_argument('--lang', help='Language code filter, e.g. en')
    ap.add_argument('--limit', type=int, default=500, help='Max tweets to fetch')
    ap.add_argument('--output', default='tweets_no_api', help='Base output filename')
    ap.add_argument('--no-sentiment', action='store_true')
    args = ap.parse_args()

    query = build_query(args.keyword, args.since, args.until, args.lang)
    print('Query:', query)
    tweets = scrape(query, args.limit)
    if not tweets:
        print('No tweets retrieved.')
        return
    enriched = enrich(tweets, with_sentiment=not args.no_sentiment)
    write_outputs(Path(args.output), enriched)
    summarize(enriched)

if __name__ == '__main__':
    main()
