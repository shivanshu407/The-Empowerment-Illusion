"""
scrape_choli_comments_ytdlp.py
Alternative method using yt-dlp to scrape comments for "Choli Ke Peeche" (1993)
URL: https://www.youtube.com/watch?v=3OXiqmUhB70
"""

import subprocess
import json
import csv
import time
from pathlib import Path

VIDEO_URL = "https://www.youtube.com/watch?v=3OXiqmUhB70"

def get_video_info():
    """Get basic video information"""
    try:
        print("Getting video information...")
        proc = subprocess.run([
            'yt-dlp', '--dump-json', '--skip-download', VIDEO_URL
        ], capture_output=True, text=True, timeout=60)
        
        if proc.returncode == 0:
            data = json.loads(proc.stdout)
            print(f"✓ Video: {data.get('title')}")
            print(f"✓ Channel: {data.get('uploader')}")
            print(f"✓ Views: {data.get('view_count')}")
            print(f"✓ Duration: {data.get('duration')} seconds")
            return data
        else:
            print(f"✗ Failed to get video info: {proc.stderr}")
            return None
    except Exception as e:
        print(f"✗ Error getting video info: {e}")
        return None

def scrape_comments_with_ytdlp():
    """Scrape comments using yt-dlp"""
    print("="*60)
    print("CHOLI KE PEECHE - COMMENT SCRAPING WITH YT-DLP")
    print("="*60)
    print(f"Video URL: {VIDEO_URL}")
    
    # Get video info first
    video_info = get_video_info()
    
    print("\nScraping comments...")
    
    try:
        # Use yt-dlp to extract comments
        proc = subprocess.run([
            'yt-dlp',
            '--write-comments',
            '--skip-download',
            '--extractor-args', 'youtube:comment_sort=top',  # Get top comments first
            '--output', 'choli_comments.%(ext)s',
            VIDEO_URL
        ], capture_output=True, text=True, timeout=300)  # 5 minute timeout
        
        if proc.returncode == 0:
            print("✓ Comments extraction completed")
            
            # Look for the comments file
            info_json_files = list(Path('.').glob('choli_comments.*.info.json'))
            
            if info_json_files:
                info_file = info_json_files[0]
                print(f"✓ Found info file: {info_file}")
                
                # Read the info file which contains comments
                with open(info_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                comments = data.get('comments', [])
                print(f"✓ Extracted {len(comments)} comments")
                
                return comments, video_info
            else:
                print("✗ No comments file found")
                return [], video_info
                
        else:
            print(f"✗ yt-dlp failed: {proc.stderr}")
            return [], video_info
            
    except Exception as e:
        print(f"✗ Error during comment extraction: {e}")
        return [], video_info

def process_and_save_comments(comments, video_info):
    """Process comments and save to files"""
    if not comments:
        print("No comments to process")
        return
    
    processed_comments = []
    
    for comment in comments:
        try:
            processed_comment = {
                'comment': comment.get('text', '').strip(),
                'author': comment.get('author', 'Unknown'),
                'likes': comment.get('like_count', 0),
                'timestamp': comment.get('timestamp', 0),
                'time_text': comment.get('time_text', 'Unknown'),
                'author_id': comment.get('author_id', ''),
                'is_favorited': comment.get('is_favorited', False),
                'author_is_uploader': comment.get('author_is_uploader', False)
            }
            
            if processed_comment['comment']:  # Only add if comment text exists
                processed_comments.append(processed_comment)
                
        except Exception as e:
            print(f"Error processing comment: {e}")
            continue
    
    if not processed_comments:
        print("No valid comments to save")
        return
    
    # Create timestamp for filenames
    timestamp = int(time.time())
    
    # Save as JSON
    json_filename = f"choli_comments_analysis_{timestamp}.jsonl"
    with open(json_filename, 'w', encoding='utf-8') as f:
        for comment in processed_comments:
            f.write(json.dumps(comment, ensure_ascii=False) + '\n')
    
    # Save as CSV
    csv_filename = f"choli_comments_analysis_{timestamp}.csv"
    with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
        if processed_comments:
            fieldnames = ['comment', 'author', 'likes', 'timestamp', 'time_text', 'author_id']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            
            for comment in processed_comments:
                writer.writerow({
                    'comment': comment['comment'],
                    'author': comment['author'],
                    'likes': comment['likes'],
                    'timestamp': comment['timestamp'],
                    'time_text': comment['time_text'],
                    'author_id': comment['author_id']
                })
    
    print(f"\n✓ Saved {len(processed_comments)} comments:")
    print(f"  - {json_filename}")
    print(f"  - {csv_filename}")
    
    # Show statistics
    print(f"\nComment Statistics:")
    print(f"- Total comments: {len(processed_comments)}")
    print(f"- Comments with likes: {sum(1 for c in processed_comments if c['likes'] > 0)}")
    print(f"- Max likes: {max((c['likes'] for c in processed_comments), default=0)}")
    print(f"- Average comment length: {sum(len(c['comment']) for c in processed_comments) / len(processed_comments):.1f} characters")
    
    # Show top comments by likes
    print(f"\nTop Comments by Likes:")
    sorted_comments = sorted(processed_comments, key=lambda x: x['likes'], reverse=True)
    for i, comment in enumerate(sorted_comments[:5]):
        comment_preview = comment['comment'][:100] + '...' if len(comment['comment']) > 100 else comment['comment']
        print(f"{i+1}. [{comment['likes']} likes] {comment_preview}")
    
    return json_filename, csv_filename

def cleanup_temp_files():
    """Clean up temporary files created by yt-dlp"""
    temp_files = list(Path('.').glob('choli_comments.*'))
    for file in temp_files:
        if file.suffix in ['.info.json', '.live_chat.json']:
            try:
                file.unlink()
                print(f"✓ Cleaned up: {file}")
            except:
                pass

def main():
    """Main function"""
    try:
        # Scrape comments
        comments, video_info = scrape_comments_with_ytdlp()
        
        if comments:
            # Process and save
            result = process_and_save_comments(comments, video_info)
            
            print("\n" + "="*60)
            print("SCRAPING COMPLETE - READY FOR ANALYSIS")
            print("="*60)
            print("Next steps:")
            print("1. Run sentiment analysis on the collected comments")
            print("2. Compare with Besharam Rang comment patterns")
            print("3. Analyze 1993 vs 2022 audience awareness differences")
            
        else:
            print("\n✗ No comments were collected")
            print("This might be due to:")
            print("- Comments disabled on the video")
            print("- Network issues")
            print("- YouTube rate limiting")
            
    except Exception as e:
        print(f"\n✗ Error in main execution: {e}")
        
    finally:
        # Clean up temporary files
        cleanup_temp_files()

if __name__ == "__main__":
    main()