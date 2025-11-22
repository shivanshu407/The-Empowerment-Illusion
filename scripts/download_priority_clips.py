import pandas as pd
import yt_dlp
import os
import time

DATA_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data"
CLIPS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/film_clips"
FILMS_CSV = os.path.join(DATA_DIR, "vibe3_films_60.csv")

# Priority films to download (Traditional Female Lead that are missing)
PRIORITY_FILMS = [
    "Dilwale Dulhania Le Jayenge",
    "Pretty Woman", 
    "The Notebook",
    "Kabhi Khushi Kabhie Gham"
]

def sanitize_filename(name):
    import re
    return re.sub(r'[\\/*?:"<>|]', "", name).replace(" ", "_")

def search_and_download_clip(film_title, clip_description, output_dir):
    """Search YouTube for specific film clips and download"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    safe_clip_name = sanitize_filename(f"{film_title}_{clip_description}")
    output_path = os.path.join(output_dir, f"{safe_clip_name}.mp4")
    
    if os.path.exists(output_path):
        print(f"✓ Clip already exists: {safe_clip_name}")
        return output_path
    
    # Enhanced search query for better results
    search_query = f"{film_title} {clip_description} scene"
    
    ydl_opts = {
        'format': 'best[height<=720]',
        'outtmpl': output_path,
        'quiet': False,
        'no_warnings': False,
        'extract_flat': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Searching: {search_query}")
            # Search and download the first result
            ydl.download([f"ytsearch1:{search_query}"])
        print(f"  ✓ Downloaded: {safe_clip_name}")
        return output_path
    except Exception as e:
        print(f"  ✗ Failed: {e}")
        return None

def download_priority_clips():
    """Download clips for priority Traditional Female Lead films"""
    df = pd.read_csv(FILMS_CSV)
    
    # Filter for priority films
    priority_df = df[df['Title'].isin(PRIORITY_FILMS)]
    
    print("=" * 70)
    print("DOWNLOADING CLIPS FOR TRADITIONAL FEMALE LEAD FILMS")
    print("=" * 70)
    print(f"Target: {len(priority_df)} films\n")
    
    success_count = 0
    total_clips = 0
    
    for idx, row in priority_df.iterrows():
        title = row['Title']
        clips_str = row['Key_Clips_To_Analyze']
        
        print(f"\n[{idx+1}] {title} ({row['Year']}, {row['Country']})")
        print("-" * 70)
        
        # Parse the clips
        clips = [c.strip() for c in clips_str.split(',')]
        
        for clip_idx, clip_desc in enumerate(clips[:2], 1):  # Download first 2 clips per film
            print(f"  Clip {clip_idx}/2: {clip_desc}")
            result = search_and_download_clip(title, clip_desc, CLIPS_DIR)
            if result:
                success_count += 1
            total_clips += 1
            
            # Be respectful to YouTube
            time.sleep(3)
    
    print("\n" + "=" * 70)
    print("DOWNLOAD SUMMARY")
    print("=" * 70)
    print(f"Films Processed: {len(priority_df)}")
    print(f"Clips Downloaded: {success_count}/{total_clips}")
    print(f"Success Rate: {success_count/total_clips*100:.1f}%")
    print(f"Location: {CLIPS_DIR}")

if __name__ == "__main__":
    download_priority_clips()
