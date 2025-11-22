"""youtube_scroll_simple.py
Simplified YouTube comment scraper using Playwright - ROBUST VERSION
Handles errors gracefully, continues on failures.
"""
import sys
import io
# Force UTF-8 encoding for stdout
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import asyncio
import json
import time
from pathlib import Path
from playwright.async_api import async_playwright

URL = 'https://www.youtube.com/watch?v=huxhqphtDrM'
OUTPUT = 'yt_scroll_all_comments.jsonl'
MAX_MINUTES = 180
CHECKPOINT_SECONDS = 300

async def scrape():
    start_time = time.time()
    last_checkpoint = start_time
    seen = set()
    buffer = []
    
    async with async_playwright() as pw:
        print("Launching browser...")
        browser = await pw.chromium.launch(headless=True)
        page = await browser.new_page()
        
        print(f"Navigating to {URL}...")
        await page.goto(URL, wait_until='domcontentloaded')
        await asyncio.sleep(5)
        
        print("Scrolling to comments...")
        await page.evaluate('window.scrollBy(0, 800)')
        await asyncio.sleep(4)
        
        print("Starting comment extraction...")
        stagnation = 0
        prev_count = 0
        
        while True:
            # Scroll
            await page.evaluate('window.scrollBy(0, document.body.scrollHeight)')
            await asyncio.sleep(4)
            
            # Extract comments
            try:
                threads = await page.query_selector_all('ytd-comment-thread-renderer')
                for thread in threads:
                    try:
                        text_el = await thread.query_selector('#content-text')
                        if not text_el:
                            continue
                        text = await text_el.inner_text()
                        text = text.strip()
                        if not text or text in seen:
                            continue
                        
                        # Get other fields with error handling
                        try:
                            author_el = await thread.query_selector('#author-text')
                            author = await author_el.inner_text() if author_el else ''
                        except:
                            author = ''
                        
                        try:
                            like_el = await thread.query_selector('span#vote-count-middle')
                            likes_str = await like_el.inner_text() if like_el else '0'
                            # Parse likes
                            likes_str = likes_str.replace(',', '').lower().strip()
                            if 'k' in likes_str:
                                likes = int(float(likes_str.replace('k', '')) * 1000)
                            elif 'm' in likes_str:
                                likes = int(float(likes_str.replace('m', '')) * 1000000)
                            else:
                                likes = int(likes_str) if likes_str.isdigit() else 0
                        except:
                            likes = 0
                        
                        seen.add(text)
                        buffer.append({
                            'text': text,
                            'author': author.strip(),
                            'likes': likes,
                            'scraped_at': time.time()
                        })
                    except Exception as e:
                        continue
            except Exception as e:
                print(f"⚠ Extraction error (continuing): {str(e)[:50]}")
            
            # Checkpoint
            now = time.time()
            if now - last_checkpoint >= CHECKPOINT_SECONDS:
                if buffer:
                    with open(OUTPUT, 'a', encoding='utf-8') as f:
                        for item in buffer:
                            f.write(json.dumps(item, ensure_ascii=False) + '\n')
                    buffer.clear()
                elapsed_min = (now - start_time) / 60
                print(f"[{elapsed_min:.1f}m] Checkpoint: {len(seen):,} unique comments")
                last_checkpoint = now
            
            # Check stagnation
            if len(seen) == prev_count:
                stagnation += 1
            else:
                stagnation = 0
            prev_count = len(seen)
            
            # Stop conditions
            if (now - start_time) / 60 >= MAX_MINUTES:
                print(f"[DONE] Max time reached ({MAX_MINUTES}min)")
                break
            if stagnation >= 20:
                print(f"[DONE] No new comments for {stagnation} cycles")
                break
        
        # Final checkpoint
        if buffer:
            with open(OUTPUT, 'a', encoding='utf-8') as f:
                for item in buffer:
                    f.write(json.dumps(item, ensure_ascii=False) + '\n')
        
        await browser.close()
        
        print(f"\n[COMPLETE] Scraping complete!")
        print(f"  Total unique comments: {len(seen):,}")
        print(f"  Output file: {OUTPUT}")

if __name__ == '__main__':
    asyncio.run(scrape())
