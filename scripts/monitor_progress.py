import os
import time
import pandas as pd
import sys

DATA_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data"
VIDEOS_DIR = os.path.join(DATA_DIR, "videos")
COMMENTS_DIR = os.path.join(DATA_DIR, "comments")
METRICS_FILE = os.path.join(DATA_DIR, "video_metrics.csv")
SONGS_FILE = os.path.join(DATA_DIR, "item_songs_50.csv")

def get_file_count(directory, extension):
    if not os.path.exists(directory):
        return 0
    return len([f for f in os.listdir(directory) if f.endswith(extension)])

def get_csv_rows(filepath):
    if not os.path.exists(filepath):
        return 0
    try:
        df = pd.read_csv(filepath)
        return len(df)
    except:
        return 0

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    print("Starting VIBE 2.0 Progress Monitor...")
    total_songs = get_csv_rows(SONGS_FILE)
    
    while True:
        clear_screen()
        
        videos_count = get_file_count(VIDEOS_DIR, ".mp4") + get_file_count(VIDEOS_DIR, ".webm")
        comments_count = get_file_count(COMMENTS_DIR, ".csv")
        analyzed_count = get_csv_rows(METRICS_FILE)
        
        print("========================================")
        print("   VIBE 2.0: DATA COLLECTION STATUS     ")
        print("========================================")
        print(f"Target Songs:      {total_songs}")
        print("----------------------------------------")
        print(f"Videos Downloaded: {videos_count} / {total_songs}   [{videos_count/total_songs*100:.1f}%]")
        print(f"Comments Scraped:  {comments_count} / {total_songs}   [{comments_count/total_songs*100:.1f}%]")
        print(f"AI Analyzed:       {analyzed_count} / {total_songs}   [{analyzed_count/total_songs*100:.1f}%]")
        print("----------------------------------------")
        print("\nLatest AI Metrics (Last 3):")
        
        if os.path.exists(METRICS_FILE):
            try:
                df = pd.read_csv(METRICS_FILE)
                if not df.empty:
                    print(df.tail(3)[['Filename', 'Body_Face_Ratio', 'Skin_Exposure_Pct']].to_string(index=False))
            except:
                print("Reading metrics...")
        
        print("\n(Press Ctrl+C to stop monitoring)")
        time.sleep(2)

if __name__ == "__main__":
    main()
