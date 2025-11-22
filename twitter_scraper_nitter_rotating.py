"""twitter_scraper_nitter_rotating.py
Hybrid phase 1: rotate among public Nitter mirrors with backoff to gather tweets.
If insufficient tweets collected (< --min-success) it can exit with code 2 so a
Playwright fallback can be launched (phase 2).

Usage:
  python twitter_scraper_nitter_rotating.py --query "Besharam Rang" --pages 400 \
     --min-success 500 --output nitter_rot_stage1

Exit codes:
 0 = success (>= min-success)
 1 = fatal error (no mirrors reachable)
 2 = insufficient data (fallback recommended)
"""
from __future__ import annotations
import argparse, random, time, json, sys, hashlib
from pathlib import Path
from typing import List, Dict, Set
import requests
from bs4 import BeautifulSoup

MIRRORS = [
    'https://nitter.net',
    'https://nitter.pufe.org',
    'https://nitter.lucabased.xyz',
    'https://nitter.poast.org',
    'https://nitter.salastil.com',
    'https://nitter.tux.pizza',
    'https://nitter.fediflix.org'
]

HEADERS = {"User-Agent": "Mozilla/5.0 (Academic Research)"}


def parse_args():
    ap = argparse.ArgumentParser(description='Rotating Nitter mirror scraper with backoff.')
    ap.add_argument('--query', required=True)
    ap.add_argument('--pages', type=int, default=200)
    ap.add_argument('--delay', type=float, default=1.5, help='Base delay between successful pages')
    ap.add_argument('--max-backoff', type=float, default=30.0)
    ap.add_argument('--output', default='nitter_rot')
    ap.add_argument('--min-success', type=int, default=300, help='Minimum tweets required for success exit code 0')
    ap.add_argument('--no-sentiment', action='store_true')
    return ap.parse_args()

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
    if s >= 0.05: return 'Positive'
    if s <= -0.05: return 'Negative'
    return 'Neutral'


def fetch_page(mirror: str, query: str, page: int, timeout=25):
    url = f"{mirror}/search?f=tweets&q={requests.utils.quote(query)}&page={page}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=timeout)
        return r.status_code, r.text
    except requests.RequestException as e:
        return None, str(e)


def parse_tweets(html: str):
    soup = BeautifulSoup(html, 'html.parser')
    items = soup.select('div.timeline > div.timeline-item')
    for item in items:
        content = item.select_one('.tweet-content')
        if not content:
            continue
        text = content.get_text('\n').strip()
        if not text:
            continue
        user_el = item.select_one('.username')
        user = user_el.get_text(strip=True) if user_el else ''
        date_el = item.select_one('span.tweet-date > a')
        link = date_el['href'] if date_el and date_el.has_attr('href') else ''
        ts = date_el.get('title','') if date_el else ''
        stats_el = item.select_one('.tweet-stats')
        replies = retweets = likes = 0
        if stats_el:
            spans = stats_el.select('span')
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
            'id': link.split('/')[-1] if link else hashlib.sha1(text.encode()).hexdigest(),
            'user': user,
            'text': text,
            'timestamp': ts,
            'link': f"https://twitter.com{link}" if link else '',
            'replies': replies,
            'retweets': retweets,
            'likes': likes
        }


def main():
    args = parse_args()
    analyzer = SentimentIntensityAnalyzer() if (not args.no_sentiment and VADER_AVAILABLE) else None

    out_jsonl = Path(args.output + '.jsonl')
    seen: Set[str] = set()
    success_count = 0

    mirrors = MIRRORS.copy()
    random.shuffle(mirrors)
    backoff = args.delay
    consecutive_fail = 0

    for page in range(1, args.pages+1):
        mirror = mirrors[page % len(mirrors)]  # rotate
        status, body = fetch_page(mirror, args.query, page)
        if status != 200:
            consecutive_fail += 1
            backoff = min(backoff * 1.6, args.max_backoff)
            print(f"Page {page}: mirror {mirror} status={status} fail={consecutive_fail} backoff={backoff:.1f}s")
            if consecutive_fail >= len(mirrors)*2:
                print('Too many consecutive failures; stopping early.')
                break
            time.sleep(backoff + random.uniform(0, 1.0))
            continue

        consecutive_fail = 0
        backoff = args.delay  # reset on success
        new_this_page = 0
        for tw in parse_tweets(body):
            tid = tw['id']
            if tid in seen:
                continue
            seen.add(tid)
            if analyzer:
                tw['sentiment'] = sentiment_label(analyzer, tw['text'])
                tw['themes'] = ','.join(detect_themes(tw['text'])) or ''
            with out_jsonl.open('a', encoding='utf-8') as f:
                f.write(json.dumps(tw, ensure_ascii=False)+'\n')
            success_count += 1
            new_this_page += 1
        print(f"Page {page}: {new_this_page} new (total {success_count}) via {mirror}")
        if success_count >= args.min_success:
            print('Minimum success threshold reached.')
            break
        time.sleep(args.delay + random.uniform(0, 0.5))

    if success_count == 0:
        print('No data collected from mirrors. Exiting 1.')
        sys.exit(1)
    if success_count < args.min_success:
        print(f"Collected {success_count} < min-success {args.min_success}. Suggest fallback browser scraper. Exit 2.")
        sys.exit(2)
    print(f"Success. Collected {success_count} tweets. Exit 0.")

if __name__ == '__main__':
    main()
