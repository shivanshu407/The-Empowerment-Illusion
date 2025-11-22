import pandas as pd
import yt_dlp
import os
import re
import time

DATA_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data"
CLIPS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/film_clips"
TRAILERS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/trailers"
PILOT_CSV = os.path.join(DATA_DIR, "vibe3_films_60.csv")

def sanitize_filename(name):
    return re.sub(r'[\\/*?:"<>|]', "", name).replace(" ", "_")

def download_trailer(url, title, output_dir):
    """Download trailer from YouTube URL"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    safe_title = sanitize_filename(title)
    output_path = os.path.join(output_dir, f"{safe_title}_trailer.mp4")
    
    if os.path.exists(output_path):
        print(f"Trailer already exists: {safe_title}")
        return output_path
    
    ydl_opts = {
        'format': 'best[height<=720]',
        'outtmpl': output_path,
        'quiet': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading trailer: {title}")
            ydl.download([url])
        print(f"  -> Done: {safe_title}")
        return output_path
    except Exception as e:
        print(f"  -> Failed: {e}")
        return None

def download_trailers_only():
    """Download only trailers for all 60 films first"""
    df = pd.read_csv(PILOT_CSV)
    
    print("=== VIBE 3.0: Downloading Trailers (60 films) ===\n")
    print(f"Total films: {len(df)}")
    
    success_count = 0
    failed_count = 0
    
    for idx, row in df.iterrows():
        title = row['Title']
        trailer_url = row['Trailer_URL']
        
        print(f"\n[{idx+1}/{len(df)}] Processing: {title}")
        
        result = download_trailer(trailer_url, title, TRAILERS_DIR)
        if result:
            success_count += 1
        else:
            failed_count += 1
        
        # Sleep to be respectful to YouTube
        if idx < len(df) - 1:
            time.sleep(2)
    
    print(f"\n=== Trailer Download Complete ===")
    print(f"Success: {success_count}/{len(df)}")
    print(f"Failed: {failed_count}/{len(df)}")
    print(f"Location: {TRAILERS_DIR}")

def main():
    # For now, just download trailers
    # Clips can be downloaded later as they require searching
    download_trailers_only()

if __name__ == "__main__":
    main()
