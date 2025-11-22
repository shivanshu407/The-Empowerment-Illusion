"""twitter_scraper_nitter.py
Fallback lightweight scraper using a Nitter instance (HTML mirror of Twitter).
NOTE: Availability of public Nitter instances fluctuates; choose a stable mirror.

Features:
- Query search pages (?q=...) paginated via &page=
- Collect tweet text, username, posted time, stats (if exposed)
- Dedupe by tweet link (ID)
- Periodic checkpoint writes

Usage Example:
    python twitter_scraper_nitter.py --query "Besharam Rang" --pages 50 --output nitter_besharam

Dependencies:
    pip install requests beautifulsoup4 vaderSentiment
"""
from __future__ import annotations
import requests, time, json, argparse, hashlib, sys
from pathlib import Path
from bs4 import BeautifulSoup
from typing import Set, Dict, Any

try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    VADER_AVAILABLE = True
except ImportError:
    VADER_AVAILABLE = False

DEFAULT_NITTER = 'https://nitter.net'  # Change to another mirror if rate-limited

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

def fetch_page(base: str, query: str, page: int, timeout=25):
    url = f"{base}/search?f=tweets&q={requests.utils.quote(query)}&page={page}"
    r = requests.get(url, timeout=timeout, headers={'User-Agent': 'Mozilla/5.0 (Academic)'} )
    if r.status_code != 200:
        print(f"Page {page} HTTP {r.status_code}")
        return None
    return r.text

def parse_tweets(html: str):
    soup = BeautifulSoup(html, 'html.parser')
    timeline = soup.select('div.timeline > div.timeline-item')
    for item in timeline:
        content_el = item.select_one('.tweet-content')
        if not content_el:
            continue
        text = content_el.get_text('\n').strip()
        if not text:
            continue
        user_el = item.select_one('.username')
        user = user_el.get_text(strip=True) if user_el else ''
        date_el = item.select_one('span.tweet-date > a')
        link = date_el['href'] if date_el and date_el.has_attr('href') else ''
        ts = date_el.get('title','') if date_el else ''
        stats_el = item.select_one('.tweet-stats')
        replies = retweets = likes = None
        if stats_el:
            spans = stats_el.select('span')
            # Typically order: replies, retweets, likes
            def parse_num(s):
                s=s.replace(',','')
                try:
                    if s.lower().endswith('k'):
                        return int(float(s[:-1])*1000)
                    return int(s)
                except: return 0
            if len(spans) >= 3:
                replies = parse_num(spans[0].get_text(strip=True))
                retweets = parse_num(spans[1].get_text(strip=True))
                likes = parse_num(spans[2].get_text(strip=True))
        yield {
            'id': link.split('/')[-1] if link else None,
            'user': user,
            'text': text,
            'timestamp': ts,
            'link': f"https://twitter.com{link}" if link else '',
            'replies': replies,
            'retweets': retweets,
            'likes': likes
        }

def main():
    ap = argparse.ArgumentParser(description='Nitter-based tweet scraper (fallback).')
    ap.add_argument('--query', required=True)
    ap.add_argument('--pages', type=int, default=30, help='Number of pages to iterate')
    ap.add_argument('--base', default=DEFAULT_NITTER, help='Nitter base URL')
    ap.add_argument('--delay', type=float, default=1.2, help='Delay between pages (s)')
    ap.add_argument('--output', default='nitter_tweets')
    ap.add_argument('--no-sentiment', action='store_true')
    args = ap.parse_args()

    analyzer = None
    if not args.no_sentiment and VADER_AVAILABLE:
        from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
        analyzer = SentimentIntensityAnalyzer()

    out_jsonl = Path(args.output + '.jsonl')
    seen = set()
    count = 0

    for page in range(1, args.pages+1):
        html = fetch_page(args.base, args.query, page)
        if html is None:
            print('Stopping due to fetch error.')
            break
        new_this_page = 0
        for tw in parse_tweets(html):
            tid = tw['id'] or hashlib.sha1(tw['text'].encode()).hexdigest()
            if tid in seen:
                continue
            seen.add(tid)
            if analyzer:
                tw['sentiment'] = sentiment_label(analyzer, tw['text'])
                tw['themes'] = ','.join(detect_themes(tw['text'])) or ''
            with out_jsonl.open('a', encoding='utf-8') as f:
                f.write(json.dumps(tw, ensure_ascii=False)+'\n')
            count += 1
            new_this_page += 1
        print(f"Page {page}: {new_this_page} new (total {count})")
        if new_this_page == 0:
            print('No new tweets on this page; likely end of results.')
            break
        time.sleep(args.delay)

    print(f"Done. Total unique tweets: {count}. Output -> {out_jsonl}")

if __name__ == '__main__':
    from pathlib import Path
    main()
