"""
process_choli_comments.py
Process the extracted comments from the JSON file and create analysis files
"""

import json
import csv
import time
from pathlib import Path

def process_json_comments():
    """Process the comments from the choli_comments.info.json file"""
    print("="*60)
    print("PROCESSING CHOLI KE PEECHE COMMENTS")
    print("="*60)
    
    # Read the JSON file
    json_file = "choli_comments.info.json"
    if not Path(json_file).exists():
        print(f"✗ JSON file {json_file} not found")
        return []
    
    print(f"Reading {json_file}...")
    
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        comments = data.get('comments', [])
        print(f"✓ Found {len(comments)} comments in JSON file")
        
        processed_comments = []
        
        for comment in comments:
            try:
                processed_comment = {
                    'comment': comment.get('text', '').strip(),
                    'author': comment.get('author', 'Unknown'),
                    'likes': comment.get('like_count', 0),
                    'timestamp': comment.get('timestamp', 0),
                    'time_text': comment.get('_time_text', 'Unknown'),
                    'author_id': comment.get('author_id', ''),
                    'is_favorited': comment.get('is_favorited', False),
                    'author_is_uploader': comment.get('author_is_uploader', False)
                }
                
                if processed_comment['comment']:  # Only add if comment text exists
                    processed_comments.append(processed_comment)
                    
            except Exception as e:
                print(f"Error processing comment: {e}")
                continue
        
        print(f"✓ Processed {len(processed_comments)} valid comments")
        return processed_comments
        
    except Exception as e:
        print(f"✗ Error reading JSON file: {e}")
        return []

def save_processed_comments(comments):
    """Save processed comments to files with analysis-ready format"""
    if not comments:
        print("No comments to save")
        return
    
    timestamp = int(time.time())
    
    # Save as CSV (matching Besharam Rang format)
    csv_filename = f"choli_comments_analysis_{timestamp}.csv"
    with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['Comment', 'Author', 'Likes', 'Sentiment', 'Themes', 'Timestamp']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        
        for comment in comments:
            writer.writerow({
                'Comment': comment['comment'],
                'Author': comment['author'],
                'Likes': comment['likes'],
                'Sentiment': '',  # To be filled by sentiment analysis
                'Themes': '',     # To be filled by theme analysis
                'Timestamp': comment['timestamp']
            })
    
    # Save as JSONL for additional processing
    jsonl_filename = f"choli_comments_analysis_{timestamp}.jsonl"
    with open(jsonl_filename, 'w', encoding='utf-8') as f:
        for comment in comments:
            f.write(json.dumps(comment, ensure_ascii=False) + '\n')
    
    print(f"\n✓ Saved {len(comments)} comments:")
    print(f"  - {csv_filename}")
    print(f"  - {jsonl_filename}")
    
    return csv_filename, jsonl_filename

def analyze_comments(comments):
    """Analyze the comments for basic patterns"""
    if not comments:
        return
    
    print(f"\nCOMMENT ANALYSIS:")
    print(f"- Total comments: {len(comments)}")
    print(f"- Comments with likes: {sum(1 for c in comments if c['likes'] > 0)}")
    print(f"- Max likes: {max((c['likes'] for c in comments), default=0)}")
    print(f"- Average comment length: {sum(len(c['comment']) for c in comments) / len(comments):.1f} characters")
    
    # Show top comments by likes
    print(f"\nTOP COMMENTS BY LIKES:")
    sorted_comments = sorted(comments, key=lambda x: x['likes'], reverse=True)
    for i, comment in enumerate(sorted_comments[:10]):
        comment_preview = comment['comment'][:80] + '...' if len(comment['comment']) > 80 else comment['comment']
        print(f"{i+1}. [{comment['likes']} likes] {comment_preview}")
    
    # Look for patterns that might indicate objectification awareness
    print(f"\nSEARCHING FOR OBJECTIFICATION AWARENESS:")
    objectification_keywords = [
        'vulgar', 'inappropriate', 'objectifying', 'sexist', 'wrong', 'shameful',
        'bad', 'hate', 'disgusting', 'awful', 'terrible', 'horrible'
    ]
    
    awareness_comments = []
    for comment in comments:
        comment_text = comment['comment'].lower()
        for keyword in objectification_keywords:
            if keyword in comment_text:
                awareness_comments.append({
                    'comment': comment['comment'],
                    'keyword': keyword,
                    'likes': comment['likes']
                })
                break
    
    print(f"Found {len(awareness_comments)} comments with potential objectification awareness")
    for comment in awareness_comments[:5]:
        print(f"  [{comment['likes']} likes] Keyword '{comment['keyword']}': {comment['comment'][:60]}...")
    
    # Compare with 2022 patterns
    print(f"\nCOMPARISON CONTEXT:")
    print("Besharam Rang 2022:")
    print("- 13,709 comments analyzed")
    print("- Only 2.59% mentioned objectification")
    print("- Dominated by celebration and praise")
    print()
    print("Choli Ke Peeche 1993:")
    print(f"- {len(comments)} comments analyzed")
    print(f"- {len(awareness_comments)} comments ({len(awareness_comments)/len(comments)*100:.1f}%) show potential criticism")
    print("- More direct reference to the controversial nature")

def main():
    """Main processing function"""
    # Process comments from JSON
    comments = process_json_comments()
    
    if comments:
        # Save in analysis-ready format
        csv_file, jsonl_file = save_processed_comments(comments)
        
        # Analyze patterns
        analyze_comments(comments)
        
        print("\n" + "="*60)
        print("PROCESSING COMPLETE")
        print("="*60)
        print("Files ready for comparative analysis:")
        print(f"- {csv_file} (for sentiment analysis)")
        print(f"- {jsonl_file} (for additional processing)")
        print()
        print("Next steps:")
        print("1. Run sentiment analysis on the CSV file")
        print("2. Compare with Besharam Rang patterns")
        print("3. Update comparative analysis document")
        
    else:
        print("\n✗ No comments processed")

if __name__ == "__main__":
    main()