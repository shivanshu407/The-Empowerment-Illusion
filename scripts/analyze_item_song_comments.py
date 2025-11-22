import pandas as pd
import os
import re
from collections import Counter
import glob

# Paths
COMMENTS_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/comments"
OUTPUT_CSV = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/item_song_comment_analysis.csv"

# Keywords dictionaries
KEYWORDS = {
    'Objectification': [
        'hot', 'sexy', 'bomb', 'item', 'body', 'figure', 'kiss', 'bikini', 
        'vulgar', 'cheap', 'thighs', 'navel', 'cleavage', 'porn', 'lust'
    ],
    'Aesthetic_Appreciation': [
        'beautiful', 'dance', 'moves', 'expression', 'queen', 'stunning', 
        'gorgeous', 'pretty', 'cute', 'style', 'fashion', 'look'
    ],
    'Talent_Respect': [
        'masterpiece', 'acting', 'talent', 'legend', 'icon', 'powerful', 
        'hardwork', 'energy', 'choreography', 'singer', 'voice'
    ],
    'Nostalgia': [
        'childhood', 'memories', 'old', 'gold', '90s', '2000s', 'era'
    ]
}

def analyze_text(text):
    if not isinstance(text, str):
        return {k: 0 for k in KEYWORDS.keys()}
    
    text = text.lower()
    counts = {k: 0 for k in KEYWORDS.keys()}
    
    for category, words in KEYWORDS.items():
        for word in words:
            if f" {word} " in f" {text} ":  # Simple whole word matching
                counts[category] += 1
                
    return counts

def main():
    print("Analyzing Item Song Comments...")
    
    # Get all CSV files
    csv_files = glob.glob(os.path.join(COMMENTS_DIR, "*.csv"))
    print(f"Found {len(csv_files)} comment files.")
    
    results = []
    
    for filepath in csv_files:
        filename = os.path.basename(filepath)
        song_title = filename.replace('.csv', '').replace('_', ' ')
        
        try:
            df = pd.read_csv(filepath)
            
            # Basic stats
            total_comments = len(df)
            if total_comments == 0:
                continue
                
            # Analyze comments
            category_counts = {k: 0 for k in KEYWORDS.keys()}
            
            # Process in bulk for speed
            # Combine all comments to count global frequency (faster than row by row for simple counts)
            # But row by row allows per-comment categorization if needed later. 
            # Let's do row by row to be safe with mixed types
            
            for comment in df['text']:
                counts = analyze_text(comment)
                for k, v in counts.items():
                    category_counts[k] += v
            
            # Calculate percentages
            metrics = {
                'Song_Title': song_title,
                'Total_Comments': total_comments,
            }
            
            for k, v in category_counts.items():
                metrics[f'{k}_Count'] = v
                metrics[f'{k}_Pct'] = (v / total_comments) * 100
            
            # Gaze Score: Ratio of Objectification to (Talent + Aesthetic)
            # Higher = More Male Gaze
            positive_mentions = metrics['Talent_Respect_Count'] + metrics['Aesthetic_Appreciation_Count']
            if positive_mentions > 0:
                metrics['Gaze_Score'] = (metrics['Objectification_Count'] / positive_mentions) * 10
            else:
                metrics['Gaze_Score'] = 0
                
            results.append(metrics)
            # print(f"Processed: {song_title}")
            
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            
    # Save results
    results_df = pd.read_json(pd.DataFrame(results).to_json()) # Normalize
    results_df = pd.DataFrame(results)
    results_df.to_csv(OUTPUT_CSV, index=False)
    
    print("\nAnalysis Complete!")
    print(f"Top 5 Most Objectified Songs (by Gaze Score):")
    print(results_df.sort_values('Gaze_Score', ascending=False)[['Song_Title', 'Gaze_Score']].head(5))
    
    print(f"\nSaved to: {OUTPUT_CSV}")

if __name__ == "__main__":
    main()
