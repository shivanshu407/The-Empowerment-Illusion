import pandas as pd
import subprocess
import time
import os
import sys

CSV_PATH = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/item_songs_50.csv"

def get_youtube_url(query):
    """
    Uses yt-dlp to search for a video and return its URL.
    """
    cmd = [
        'yt-dlp', 
        f"ytsearch1:{query}", 
        '--print', 'webpage_url',
        '--skip-download',
        '--no-playlist'
    ]
    try:
        # Run yt-dlp command
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
        if result.returncode == 0:
            url = result.stdout.strip()
            if url.startswith('http'):
                return url
    except Exception as e:
        print(f"Error running yt-dlp: {e}")
    return None

def fetch_urls():
    if not os.path.exists(CSV_PATH):
        print(f"Error: {CSV_PATH} not found.")
        return

    df = pd.read_csv(CSV_PATH)
    
    print(f"Found {len(df)} songs. Starting URL fetch with yt-dlp...")
    
    for index, row in df.iterrows():
        if pd.notna(row['YouTube_URL']) and str(row['YouTube_URL']).strip() != "":
            print(f"Skipping {row['Title']} (URL exists)")
            continue
            
        query = f"{row['Title']} {row['Movie']} video song official"
        print(f"Searching for: {query}")
        
        url = get_youtube_url(query)
        
        if url:
            df.at[index, 'YouTube_URL'] = url
            print(f"  -> Found: {url}")
        else:
            print("  -> No result found.")
        
        # Save periodically
        if index % 5 == 0:
            df.to_csv(CSV_PATH, index=False)
            
        time.sleep(1) # Be nice to YouTube

    df.to_csv(CSV_PATH, index=False)
    print("Done! URLs updated.")

if __name__ == "__main__":
    fetch_urls()
