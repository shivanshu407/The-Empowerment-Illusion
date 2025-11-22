"""extract_choli_frames.py
Extract frames from Choli Ke Peeche video for comparative analysis
"""
import subprocess
import os
from pathlib import Path

VIDEO_URL = "https://www.youtube.com/watch?v=3OXiqmUhB70"
OUTPUT_DIR = "analysis_frames_old"

# Frame timestamps for analysis
TIMESTAMPS = [
    ("00:00:15", "choli_00_15_opening_gaze.jpg", "Opening - establishing objectification premise"),
    ("00:00:45", "choli_00_45_dance_focus.jpg", "Dance focus - performance for male pleasure"),
    ("00:01:20", "choli_01_20_costume_emphasis.jpg", "Costume emphasis - clothing as barrier"),
    ("00:01:50", "choli_01_50_body_movement.jpg", "Body movement - sexualized choreography"),
    ("00:02:15", "choli_02_15_camera_angle.jpg", "Camera angle - male gaze positioning"),
    ("00:02:45", "choli_02_45_crowd_reaction.jpg", "Crowd reaction - male audience visible"),
    ("00:03:10", "choli_03_10_male_audience.jpg", "Male audience - voyeurism normalized"),
    ("00:03:40", "choli_03_40_performance_end.jpg", "Performance end - objectification resolution")
]

def create_output_dir():
    """Create output directory if it doesn't exist"""
    Path(OUTPUT_DIR).mkdir(exist_ok=True)
    print(f"✓ Created directory: {OUTPUT_DIR}")

def get_video_info():
    """Get video information"""
    try:
        proc = subprocess.run([
            'yt-dlp', '--dump-json', '--skip-download', VIDEO_URL
        ], capture_output=True, text=True, timeout=30)
        
        if proc.returncode == 0:
            import json
            data = json.loads(proc.stdout)
            print(f"✓ Video: {data.get('title')}")
            print(f"✓ Duration: {data.get('duration')} seconds")
            return True
        else:
            print(f"✗ Failed to get video info: {proc.stderr}")
            return False
    except Exception as e:
        print(f"✗ Error getting video info: {e}")
        return False

def extract_frame(timestamp, filename, description):
    """Extract a single frame using yt-dlp + ffmpeg"""
    print(f"\nExtracting {timestamp} - {description}")
    
    try:
        # Get direct video URL
        proc1 = subprocess.run([
            'yt-dlp', '--get-url', '--format', 'best[height<=720]', VIDEO_URL
        ], capture_output=True, text=True, timeout=30)
        
        if proc1.returncode != 0:
            print(f"✗ Failed to get direct URL")
            return False
        
        direct_url = proc1.stdout.strip()
        output_path = os.path.join(OUTPUT_DIR, filename)
        
        # Extract frame using ffmpeg
        proc2 = subprocess.run([
            'ffmpeg', '-ss', timestamp, '-i', direct_url, 
            '-frames:v', '1', '-q:v', '2', 
            '-y', output_path  # -y to overwrite
        ], capture_output=True, text=True, timeout=60)
        
        if proc2.returncode == 0:
            print(f"✓ Saved: {filename}")
            return True
        else:
            print(f"✗ FFmpeg error: {proc2.stderr[:100]}")
            return False
            
    except Exception as e:
        print(f"✗ Error extracting {filename}: {e}")
        return False

def main():
    print("="*60)
    print("CHOLI KE PEECHE - FRAME EXTRACTION")
    print("="*60)
    print(f"Video URL: {VIDEO_URL}")
    print(f"Output directory: {OUTPUT_DIR}")
    
    # Create output directory
    create_output_dir()
    
    # Get video info
    if not get_video_info():
        print("\n⚠ Warning: Could not verify video, but continuing...")
    
    # Extract frames
    print("\nExtracting frames...")
    successful = 0
    
    for timestamp, filename, description in TIMESTAMPS:
        if extract_frame(timestamp, filename, description):
            successful += 1
    
    print("\n" + "="*60)
    print(f"EXTRACTION COMPLETE: {successful}/{len(TIMESTAMPS)} frames extracted")
    print("="*60)
    
    if successful > 0:
        print(f"\n✓ Frames saved to: {OUTPUT_DIR}/")
        print("✓ Next step: Run comparative visual analysis")
        
        # List extracted files
        frames_dir = Path(OUTPUT_DIR)
        if frames_dir.exists():
            files = list(frames_dir.glob("*.jpg"))
            print(f"\nExtracted files ({len(files)}):")
            for f in sorted(files):
                size_kb = f.stat().st_size / 1024
                print(f"  {f.name} ({size_kb:.1f} KB)")
    else:
        print("\n✗ No frames extracted successfully")
        print("Check your internet connection and try again")

if __name__ == '__main__':
    main()