"""twitter_scroll_playwright.py
Phase 2 fallback: headless Playwright scrolling of Twitter/X search results (public, no login).
NOTE: Layout / CSS selectors change frequently; may need maintenance.

Usage:
  python twitter_scroll_playwright.py --query "Besharam Rang" --max-minutes 10 --checkpoint 60 --target 5000 --output x_scroll_batch1

Features:
- Scroll search page
- Extract tweet containers (user, text, timestamp, stats if visible)
- De-duplicate by tweet id (status URL) unless --keep-duplicates
- Checkpoint JSONL writes
- Stop by target, time, or stagnation

Requires:
  pip install playwright
  playwright install chromium
"""
from __future__ import annotations
import asyncio, argparse, time, json, re, sys, hashlib
from pathlib import Path
from typing import Set, Dict, Any

try:
    from playwright.async_api import async_playwright
except ImportError:
    print('Playwright not installed. Run: pip install playwright && playwright install chromium', file=sys.stderr)
    sys.exit(1)

SELECTORS = {
    # Tweet article container (simplified heuristic)
    'tweet_article': 'article:has(a[href*="/status/"])',
}

TWEET_URL_RE = re.compile(r"https://(?:x|twitter)\.com/[^/]+/status/(\d+)")


def hash_text(t: str) -> str:
    return hashlib.sha1(t.encode('utf-8','ignore')).hexdigest()

async def scrape(query: str, headless: bool, checkpoint_s: int, max_minutes: float, target: int | None, output: Path, keep_duplicates: bool):
    start = time.time()
    last_checkpoint = start
    jsonl_path = output.with_suffix('.jsonl')
    seen_ids: Set[str] = set()
    total_captured = 0
    cache: Dict[str, Dict[str, Any]] = {}

    url = f"https://twitter.com/search?q={query.replace(' ', '%20')}&f=live"

    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=headless)
        ctx = await browser.new_context(viewport={'width':1280,'height':1600})
        page = await ctx.new_page()
        await page.goto(url, wait_until='domcontentloaded')
        await page.wait_for_timeout(4000)

        stagnation = 0
        prev_unique = 0

        async def extract():
            nonlocal total_captured
            articles = await page.query_selector_all(SELECTORS['tweet_article'])
            for a in articles:
                try:
                    full_html = await a.inner_html()
                    # Extract text (rough: join visible text nodes)
                    text = (await a.inner_text()).strip()
                    if not text or len(text) < 3:
                        continue
                    # Extract tweet URL
                    links = await a.query_selector_all('a')
                    tweet_id = None
                    tweet_url = None
                    for l in links:
                        href = await l.get_attribute('href')
                        if href and '/status/' in href:
                            if href.startswith('/'):
                                tweet_url = 'https://twitter.com' + href
                            else:
                                tweet_url = href
                            m = TWEET_URL_RE.search(tweet_url)
                            if m:
                                tweet_id = m.group(1)
                                break
                    if not tweet_id:
                        key = hash_text(text)
                    else:
                        key = tweet_id

                    if (not keep_duplicates) and tweet_id and tweet_id in seen_ids:
                        continue
                    if (not keep_duplicates) and (not tweet_id) and key in seen_ids:
                        continue

                    if tweet_id:
                        seen_ids.add(tweet_id)
                    else:
                        seen_ids.add(key)

                    cache[f"{key}_{time.time() if keep_duplicates else ''}"] = {
                        'id': tweet_id,
                        'url': tweet_url,
                        'text': text,
                        'captured_at': time.time()
                    }
                    total_captured += 1
                except Exception:
                    continue

        async def checkpoint(force=False):
            nonlocal last_checkpoint
            now = time.time()
            if force or (now - last_checkpoint) >= checkpoint_s:
                if cache:
                    with jsonl_path.open('a', encoding='utf-8') as f:
                        for r in cache.values():
                            f.write(json.dumps(r, ensure_ascii=False)+'\n')
                    cache.clear()
                last_checkpoint = now
                if keep_duplicates:
                    print(f"[Checkpoint] {(now-start)/60:.1f}m | duplicates kept | total captured {total_captured}")
                else:
                    print(f"[Checkpoint] {(now-start)/60:.1f}m | unique {len(seen_ids)}")

        while True:
            await extract()
            await checkpoint()
            # Scroll feed
            await page.evaluate('window.scrollBy(0, document.body.scrollHeight);')
            await page.wait_for_timeout(2000)
            current_unique = len(seen_ids)
            if current_unique == prev_unique:
                stagnation += 1
            else:
                stagnation = 0
            prev_unique = current_unique

            if target and current_unique >= target:
                print('Target reached.')
                break
            if (time.time()-start)/60 >= max_minutes:
                print('Max minutes reached.')
                break
            if stagnation >= 6:
                print('Stagnation (no growth) stopping.')
                break

        await checkpoint(force=True)
        await browser.close()

    print('Finished Twitter scroll.')
    if keep_duplicates:
        print(f'Total captured (duplicates allowed): {total_captured}')
    else:
        print(f'Total unique approx: {len(seen_ids)}')


def parse_args():
    ap = argparse.ArgumentParser(description='Playwright Twitter/X search scroll scraper.')
    ap.add_argument('--query', required=True)
    ap.add_argument('--headless', default='true', choices=['true','false'])
    ap.add_argument('--checkpoint', type=int, default=60)
    ap.add_argument('--max-minutes', type=float, default=15)
    ap.add_argument('--target', type=int)
    ap.add_argument('--keep-duplicates', action='store_true')
    ap.add_argument('--output', default='x_scroll')
    return ap.parse_args()


def main():
    args = parse_args()
    headless = args.headless.lower()=='true'
    asyncio.run(scrape(
        query=args.query,
        headless=headless,
        checkpoint_s=args.checkpoint,
        max_minutes=args.max_minutes,
        target=args.target,
        output=Path(args.output),
        keep_duplicates=args.keep_duplicates
    ))

if __name__ == '__main__':
    main()
