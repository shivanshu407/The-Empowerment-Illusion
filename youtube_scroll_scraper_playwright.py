"""youtube_scroll_scraper_playwright.py
Large-scale YouTube comment collector via headless browser scrolling (Playwright).
Goal: approach *all* loadable comments for a video.

Strategy:
- Launch Chromium headless (optionally headed for debugging)
- Navigate to video URL
- Scroll comment container repeatedly; capture rendered comments
- Extract (id, author, text, published, likes) from DOM
- Default: de-duplicate by comment id (fall back text hash) to avoid inflation from re-renders
- Option: --keep-duplicates to retain every instance (for frequency-of-render / repetition studies)
- Periodic JSONL checkpoint writes (every N seconds)
- Optional max runtime or target count cutoffs

Limitations:
- YouTube may throttle or delay loading; long runs can take hours
- Replies not harvested (top-level only) for speed
- Dynamic site changes may break selectors

Usage Example:
    python youtube_scroll_scraper_playwright.py --url https://www.youtube.com/watch?v=huxhqphtDrM \
        --headless true --max-minutes 20 --checkpoint 60 --target 25000 --output ytc_scroll_batch1

Requires:
    pip install playwright
    playwright install chromium
"""
from __future__ import annotations
import asyncio, json, time, hashlib, argparse, sys
from pathlib import Path
from typing import Dict, Any, Set

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("Playwright not installed. Run: pip install playwright && playwright install chromium", file=sys.stderr)
    sys.exit(1)

SELECTORS = {
    'comment_thread': 'ytd-comment-thread-renderer',  # container for each top-level comment
    'content_text': '#content-text',
    'author': '#author-text',
    'published': 'a[href*="/watch"] > yt-formatted-string.published-time-text',
    'like_button': 'span#vote-count-middle'
}


def hash_text(text: str) -> str:
    return hashlib.sha1(text.encode('utf-8', errors='ignore')).hexdigest()


async def scrape_comments(url: str, headless: bool, checkpoint_s: int, max_minutes: float, target: int | None, output: Path, keep_duplicates: bool):
    start_time = time.time()
    last_checkpoint = start_time
    seen_ids: Set[str] = set()
    seen_hash: Set[str] = set()
    total_new = 0

    jsonl_path = output.with_suffix('.jsonl')
    tmp_cache: Dict[str, Dict[str, Any]] = {}

    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=headless)
        ctx = await browser.new_context(viewport={'width':1280,'height':1600})
        page = await ctx.new_page()
        await page.goto(url, wait_until='domcontentloaded')
        await page.wait_for_timeout(5000)  # allow lazy loads

        # Scroll to comments section
        await page.evaluate('window.scrollBy(0, 800);')
        await page.wait_for_timeout(4000)

        async def extract_once():
            nonlocal total_new
            threads = await page.query_selector_all(SELECTORS['comment_thread'])
            for t in threads:
                try:
                    content_el = await t.query_selector(SELECTORS['content_text'])
                    if not content_el:
                        continue
                    text = (await content_el.inner_text()).strip()
                    if not text:
                        continue
                    cid = await t.get_attribute('id')  # may be None
                    author_el = await t.query_selector(SELECTORS['author'])
                    author = (await author_el.inner_text()).strip() if author_el else ''
                    like_el = await t.query_selector(SELECTORS['like_button'])
                    try:
                        likes_raw = (await like_el.inner_text()).strip() if like_el else '0'
                    except Exception:
                        likes_raw = '0'
                    published_el = await t.query_selector(SELECTORS['published'])
                    published = (await published_el.inner_text()).strip() if published_el else ''

                    # Normalize likes (YouTube sometimes uses abbreviations like 1K)
                    def parse_likes(s: str) -> int:
                        s = s.replace(',', '').lower()
                        try:
                            if s.endswith('k'):
                                return int(float(s[:-1]) * 1000)
                            if s.endswith('m'):
                                return int(float(s[:-1]) * 1_000_000)
                            return int(s)
                        except ValueError:
                            return 0

                    likes = parse_likes(likes_raw)

                    # Dedup logic (unless keep_duplicates)
                    key = (cid or hash_text(text))
                    if not keep_duplicates:
                        if cid and cid in seen_ids:
                            continue
                        if (not cid) and key in seen_hash:
                            continue
                        if cid:
                            seen_ids.add(cid)
                        else:
                            seen_hash.add(key)

                    tmp_cache[f"{key}_{time.time() if keep_duplicates else ''}"] = {
                        'id': cid,
                        'text': text,
                        'author': author,
                        'likes': likes,
                        'published': published,
                        'scraped_at': time.time()
                    }
                    total_new += 1
                except Exception:
                    continue

        async def maybe_checkpoint(force=False):
            nonlocal last_checkpoint
            now = time.time()
            if force or (now - last_checkpoint) >= checkpoint_s:
                if tmp_cache:
                    with jsonl_path.open('a', encoding='utf-8') as f:
                        for row in tmp_cache.values():
                            f.write(json.dumps(row, ensure_ascii=False)+'\n')
                    tmp_cache.clear()
                last_checkpoint = now
                elapsed = now - start_time
                if keep_duplicates:
                    print(f"[Checkpoint] {elapsed/60:.1f}m elapsed | duplicates kept | {total_new} total captured (approx writes cumulative)")
                else:
                    print(f"[Checkpoint] {elapsed/60:.1f}m elapsed | {len(seen_ids)+len(seen_hash)} unique comments saved")

        stagnation_rounds = 0
        prev_count = 0
        while True:
            # Scroll further
            await page.evaluate('window.scrollBy(0, document.body.scrollHeight);')
            await page.wait_for_timeout(4000)  # Increased wait time for content loading
            await extract_once()
            await maybe_checkpoint()

            current_count = len(seen_ids)+len(seen_hash)
            if current_count == prev_count:
                stagnation_rounds += 1
            else:
                stagnation_rounds = 0
            prev_count = current_count

            # Stop conditions
            if target and current_count >= target:
                print(f"Target {target} reached.")
                break
            if (time.time() - start_time)/60 >= max_minutes:
                print("Max minutes reached.")
                break
            if stagnation_rounds >= 15:  # Increased threshold - ~15 cycles with no growth
                print("No new comments appearing; stopping.")
                break

        await maybe_checkpoint(force=True)
        await browser.close()

    if keep_duplicates:
        print(f"Finished. Total comment captures (duplicates allowed): {total_new}. Output: {jsonl_path}")
    else:
        print(f"Finished. Total unique comments: {len(seen_ids)+len(seen_hash)}. Output: {jsonl_path}")


def parse_args():
    ap = argparse.ArgumentParser(description='Scroll scrape YouTube comments via Playwright.')
    ap.add_argument('--url', required=True, help='YouTube video URL')
    ap.add_argument('--headless', default='true', choices=['true','false'])
    ap.add_argument('--checkpoint', type=int, default=60, help='Checkpoint seconds')
    ap.add_argument('--max-minutes', type=float, default=30, help='Max runtime in minutes')
    ap.add_argument('--target', type=int, help='Target number of unique comments')
    ap.add_argument('--output', default='yt_scroll')
    ap.add_argument('--keep-duplicates', action='store_true', help='Do not deduplicate; record every captured instance (inflates count).')
    return ap.parse_args()


def main():
    args = parse_args()
    headless = args.headless.lower() == 'true'
    asyncio.run(scrape_comments(
        url=args.url,
        headless=headless,
        checkpoint_s=args.checkpoint,
        max_minutes=args.max_minutes,
        target=args.target,
        output=Path(args.output),
        keep_duplicates=args.keep_duplicates
    ))

if __name__ == '__main__':
    main()
