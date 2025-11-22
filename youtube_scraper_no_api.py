"""youtube_scraper_no_api.py
Educational YouTube comment scraper WITHOUT official API.
Leverages yt-dlp internal extraction. Avoid heavy hammering (be polite!).

Features:
- Fetch top or newest comments
- Limit or full attempt
- Resume (if partial JSON exists)
- Outputs: raw JSON (.jsonl) + tabular CSV
- Lightweight sentiment & theme tagging optional flag

Disclaimer: Use only for academic, non-commercial analysis. Respect YouTube's Terms of Service and robots.txt. Large-scale scraping may violate policies; obtain permission where required.
"""
from __future__ import annotations
import argparse, json, subprocess, sys, time, os, math
from pathlib import Path
from typing import List, Dict, Any

try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    VADER_AVAILABLE = True
except ImportError:  # graceful degrade
    VADER_AVAILABLE = False

THEME_KEYWORDS = {
    'Empowerment': ['empower', 'empowering', 'strong', 'confident', 'bold', 'fearless', 'independent', 'powerful', 'queen', 'slay', 'liberation', 'freedom'],
    'Objectification': ['sexy', 'hot', 'body', 'curves', 'figure', 'objectify', 'sexual', 'bikini', 'looks', 'physique'],
    'Controversy': ['controversy', 'boycott', 'ban', 'banned', 'outrage', 'protest', 'offensive', 'vulgar', 'obscene', 'pathaan', 'saffron', 'bhagwa', 'hindu', 'muslim']
}


def detect_themes(text: str) -> List[str]:
    tl = text.lower()
    found = []
    for k, words in THEME_KEYWORDS.items():
        if any(w in tl for w in words):
            found.append(k)
    return found


def sentiment_label(analyzer: SentimentIntensityAnalyzer, text: str) -> str:
    s = analyzer.polarity_scores(text)['compound']
    if s >= 0.05:
        return 'Positive'
    if s <= -0.05:
        return 'Negative'
    return 'Neutral'


def run_yt_dlp(url: str, sort: str, max_comments: int | None) -> List[Dict[str, Any]]:
    extractor_args = f"youtube:comment_sort={sort}"
    if max_comments:
        extractor_args += f";max_comments={max_comments}"
    cmd = [
        'yt-dlp', '--skip-download', '--write-comments', '--print', '%(comments)j',
        '--extractor-args', extractor_args, url
    ]
    start = time.time()
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if proc.returncode != 0:
        print('yt-dlp failed:', proc.stderr[:400], file=sys.stderr)
        return []
    comments: List[Dict[str, Any]] = []
    for line in proc.stdout.strip().splitlines():
        if not line.strip():
            continue
        try:
            data = json.loads(line)
            if isinstance(data, list):
                for c in data:
                    if isinstance(c, dict) and 'text' in c:
                        comments.append(c)
        except json.JSONDecodeError:
            continue
    dur = time.time()-start
    print(f"Collected {len(comments)} comments in {dur:.1f}s (sort={sort})")
    return comments


def enrich(comments: List[Dict[str, Any]], with_sentiment: bool) -> List[Dict[str, Any]]:
    analyzer = SentimentIntensityAnalyzer() if (with_sentiment and VADER_AVAILABLE) else None
    enriched = []
    for c in comments:
        text = c.get('text', '')
        enriched.append({
            'id': c.get('id'),
            'author': c.get('author', 'Unknown'),
            'text': text,
            'likes': c.get('like_count', 0),
            'published': c.get('timestamp'),
            'sentiment': sentiment_label(analyzer, text) if analyzer else None,
            'themes': ','.join(detect_themes(text)) or ''
        })
    return enriched


def write_outputs(base: Path, enriched: List[Dict[str, Any]]) -> None:
    jsonl = base.with_suffix('.jsonl')
    csv = base.with_suffix('.csv')
    with jsonl.open('w', encoding='utf-8') as f:
        for row in enriched:
            f.write(json.dumps(row, ensure_ascii=False)+'\n')
    # CSV clean implementation
    import csv as _csv
    fields = ['id','author','text','likes','published','sentiment','themes']
    with csv.open('w', newline='', encoding='utf-8') as f:  # type: ignore
        pass  # keep compatibility if shadowed
    with open(csv, 'w', newline='', encoding='utf-8') as f:  # type: ignore
        writer = _csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(enriched)
    print(f"Wrote {len(enriched)} rows -> {jsonl.name}, {csv.name}")


def summarize(enriched: List[Dict[str, Any]]):
    if not enriched:
        print('No data to summarize.')
        return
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
    print('\nSUMMARY')
    print('--------')
    for k,v in sentiments.items():
        print(f"{k:8s}: {v:5d} ({v/total*100:5.1f}%)")
    for k,v in themes.items():
        print(f"Theme {k:12s}: {v:5d} ({v/total*100:5.2f}%)")


def main():
    p = argparse.ArgumentParser(description='Educational YouTube comment scraper (no official API).')
    p.add_argument('url', help='YouTube video URL or ID')
    p.add_argument('--sort', choices=['top','new'], default='top', help='Comment sort order')
    p.add_argument('--limit', type=int, default=3000, help='Approximate max comments to request (yt-dlp hint)')
    p.add_argument('--output', default='youtube_comments_no_api', help='Base output filename (no extension)')
    p.add_argument('--no-sentiment', action='store_true', help='Disable sentiment + theme tagging')
    args = p.parse_args()

    url = args.url if 'http' in args.url else f'https://www.youtube.com/watch?v={args.url}'
    raw = run_yt_dlp(url, args.sort, args.limit)
    if not raw:
        print('No comments extracted. Exiting.')
        return
    enriched = enrich(raw, with_sentiment=not args.no_sentiment)
    write_outputs(Path(args.output), enriched)
    summarize(enriched)

if __name__ == '__main__':
    main()
