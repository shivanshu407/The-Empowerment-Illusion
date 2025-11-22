import pandas as pd
import subprocess
import os
import re

CSV_PATH = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/item_songs_50.csv"
VIDEOS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/videos"

def sanitize_filename(name):
    return re.sub(r'[\\/*?:"<>|]', "", name).replace(" ", "_")

def download_videos():
    if not os.path.exists(CSV_PATH):
        print(f"Error: {CSV_PATH} not found.")
        return

    if not os.path.exists(VIDEOS_DIR):
        os.makedirs(VIDEOS_DIR)

    df = pd.read_csv(CSV_PATH)
    
    print(f"Found {len(df)} songs. Starting video download...")
    
    for index, row in df.iterrows():
        title = row['Title']
        url = row['YouTube_URL']
        
        if pd.isna(url) or str(url).strip() == "":
            print(f"Skipping {title} (No URL)")
            continue
            
        safe_title = sanitize_filename(title)
        output_template = os.path.join(VIDEOS_DIR, f"{safe_title}.%(ext)s")
        
        # Check if file exists (checking for .mp4 or .webm)
        if os.path.exists(os.path.join(VIDEOS_DIR, f"{safe_title}.mp4")) or \
           os.path.exists(os.path.join(VIDEOS_DIR, f"{safe_title}.webm")):
            print(f"Skipping {title} (Already downloaded)")
            continue
            
        print(f"Downloading: {title} ({url})")
        
        # Download worst video quality (usually 360p/480p) to save space, but good enough for pose detection
        cmd = [
            "yt-dlp", 
            "-f", "worstvideo[ext=mp4]+worstaudio[ext=m4a]/worst[ext=mp4]/worst", 
            "-o", output_template,
            url
        ]
        
        try:
            subprocess.run(cmd, check=True)
            print(f"  -> Done.")
        except subprocess.CalledProcessError as e:
            print(f"  -> Error downloading {title}: {e}")

    print("Video download complete.")

if __name__ == "__main__":
    download_videos()
