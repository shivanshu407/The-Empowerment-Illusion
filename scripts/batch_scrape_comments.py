import pandas as pd
import subprocess
import os
import time
import re

CSV_PATH = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/item_songs_50.csv"
COMMENTS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/comments"
SCRAPER_SCRIPT = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/youtube_scraper_no_api.py"

def sanitize_filename(name):
    return re.sub(r'[\\/*?:"<>|]', "", name).replace(" ", "_")

def batch_scrape():
    if not os.path.exists(CSV_PATH):
        print(f"Error: {CSV_PATH} not found.")
        return

    if not os.path.exists(COMMENTS_DIR):
        os.makedirs(COMMENTS_DIR)

    df = pd.read_csv(CSV_PATH)
    
    print(f"Found {len(df)} songs. Starting batch scrape...")
    
    for index, row in df.iterrows():
        title = row['Title']
        url = row['YouTube_URL']
        
        if pd.isna(url) or str(url).strip() == "":
            print(f"Skipping {title} (No URL)")
            continue
            
        safe_title = sanitize_filename(title)
        output_base = os.path.join(COMMENTS_DIR, safe_title)
        output_csv = output_base + ".csv"
        
        if os.path.exists(output_csv):
            print(f"Skipping {title} (Already scraped)")
            continue
            
        print(f"Scraping comments for: {title} ({url})")
        
        cmd = [
            "python", SCRAPER_SCRIPT,
            url,
            "--limit", "1000",
            "--output", output_base
        ]
        
        try:
            subprocess.run(cmd, check=True)
            print(f"  -> Done.")
        except subprocess.CalledProcessError as e:
            print(f"  -> Error scraping {title}: {e}")
            
        time.sleep(2) # Be nice

    print("Batch scraping complete.")

if __name__ == "__main__":
    batch_scrape()
