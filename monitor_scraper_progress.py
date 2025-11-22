"""monitor_scraper_progress.py
Monitors Playwright scraper progress by checking file size and comment count.
"""
import time
from pathlib import Path
import json

def check_progress():
    filepath = Path('yt_scroll_all_comments.jsonl')
    
    if not filepath.exists():
        print("❌ File not found: yt_scroll_all_comments.jsonl")
        print("   Scraper may not have started yet or crashed.\n")
        return 0
    
    # Count comments
    count = 0
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                count += 1
    
    # Get file size
    size_mb = filepath.stat().st_size / (1024 * 1024)
    
    print(f"📊 Progress Update:")
    print(f"   Comments collected: {count:,}")
    print(f"   File size: {size_mb:.2f} MB")
    print(f"   Timestamp: {time.strftime('%H:%M:%S')}\n")
    
    return count

if __name__ == '__main__':
    check_progress()
