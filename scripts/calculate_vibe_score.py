import pandas as pd
import os

DATA_DIR = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data"
METRICS_FILE = os.path.join(DATA_DIR, "video_metrics.csv")
HEADLINES_FILE = os.path.join(DATA_DIR, "news_headlines.csv")
OUTPUT_FILE = os.path.join(DATA_DIR, "vibe_scores.csv")

def calculate_scores():
    print("Calculating VIBE Scores...")
    
    # 1. Load Visual Metrics
    if not os.path.exists(METRICS_FILE):
        print("Error: Video metrics file not found.")
        return
    
    visual_df = pd.read_csv(METRICS_FILE)
    
    # 2. Load Narrative Metrics (News Headlines)
    # We will calculate an "Objectification Frequency" from headlines
    narrative_scores = {}
    if os.path.exists(HEADLINES_FILE):
        news_df = pd.read_csv(HEADLINES_FILE)
        # Simple heuristic: Count "Objectifying" headlines per song
        # In a real NLP pipeline, we would classify each headline.
        # Here, our scraper simulation already assigned 'Sentiment': 'Objectifying'
        # so we just calculate the percentage.
        
        for song in news_df['Song'].unique():
            song_news = news_df[news_df['Song'] == song]
            total = len(song_news)
            obj_count = len(song_news[song_news['Sentiment'] == 'Objectifying'])
            narrative_scores[song] = (obj_count / total) * 100 if total > 0 else 50
    
    # 3. Merge and Calculate VIBE Score
    results = []
    
    for index, row in visual_df.iterrows():
        filename = row['Filename']
        # Extract song title from filename (simple cleanup)
        song_title = filename.replace(".mp4", "").replace("_", " ")
        
        # Normalize Metrics
        # Body-Face Ratio: Normal range 1.0 to 5.0. We cap at 10.
        # Skin Exposure: Normal range 0% to 40%.
        
        bf_score = min(row['Body_Face_Ratio'] * 10, 100) # Scale to 0-100 roughly
        skin_score = min(row['Skin_Exposure_Pct'] * 2, 100) # Scale to 0-100 roughly
        
        # Narrative Score (Default to 80 if missing, assuming high bias)
        narrative_score = narrative_scores.get(song_title, 80)
        
        # VIBE Score Formula
        # Weighted average: 40% Visual (Body), 30% Visual (Skin), 30% Narrative
        final_score = (bf_score * 0.4) + (skin_score * 0.3) + (narrative_score * 0.3)
        
        results.append({
            'Song': song_title,
            'VIBE_Score': round(final_score, 1),
            'Body_Face_Ratio': round(row['Body_Face_Ratio'], 2),
            'Skin_Exposure_Pct': round(row['Skin_Exposure_Pct'], 1),
            'Narrative_Bias_Score': round(narrative_score, 1)
        })
        
    # 4. Save Results
    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values(by='VIBE_Score', ascending=False)
    results_df.to_csv(OUTPUT_FILE, index=False)
    
    print(f"VIBE Scores calculated for {len(results_df)} songs.")
    print(f"Top Offender: {results_df.iloc[0]['Song']} (Score: {results_df.iloc[0]['VIBE_Score']})")
    print(f"Saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    calculate_scores()
