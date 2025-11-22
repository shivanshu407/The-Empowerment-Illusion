import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Paths
VIDEO_METRICS = "data/video_metrics.csv"
COMMENT_METRICS = "data/item_song_comment_analysis.csv"
FILM_SCORES = "data/empowerment_scores.csv"
OUTPUT_SCORES = "data/item_songs_scored.csv"

def clean_filename(filename):
    return filename.replace('.mp4', '').replace('_', ' ').strip()

def main():
    # Load data
    vid_df = pd.read_csv(VIDEO_METRICS)
    com_df = pd.read_csv(COMMENT_METRICS)
    film_df = pd.read_csv(FILM_SCORES)
    
    # Clean filenames for merging
    vid_df['Song_Title'] = vid_df['Filename'].apply(clean_filename)
    
    # Merge Item Song Data
    merged_df = pd.merge(com_df, vid_df, on='Song_Title', how='left')
    
    # Calculate Scores for Item Songs
    
    def calc_visual_score(row):
        if pd.isna(row['Body_Face_Ratio']):
            return None
        
        ratio_score = max(0, 100 - ((row['Body_Face_Ratio'] - 1.5) / 3.0) * 100)
        skin_score = max(0, 100 - (row['Skin_Exposure_Pct'] / 40.0) * 100)
        return (ratio_score * 0.6 + skin_score * 0.4)
        
    merged_df['Visual_Score'] = merged_df.apply(calc_visual_score, axis=1)
    
    # Comment Score
    def calc_comment_score(row):
        gaze = row['Gaze_Score']
        return max(0, 100 - (gaze / 5.0) * 100)
        
    merged_df['Comment_Score'] = merged_df.apply(calc_comment_score, axis=1)
    
    # Total VIBE Score
    def calc_total_score(row):
        if pd.notna(row['Visual_Score']):
            return (row['Visual_Score'] * 0.5) + (row['Comment_Score'] * 0.5)
        else:
            return row['Comment_Score'] # Fallback
            
    merged_df['VIBE_Score'] = merged_df.apply(calc_total_score, axis=1)
    
    # Save
    merged_df.to_csv(OUTPUT_SCORES, index=False)
    print(f"Saved scored item songs to {OUTPUT_SCORES}")
    
    # --- GENERATE CHARTS ---
    sns.set_style("whitegrid")
    
    # 1. Visual Comparison: Films vs Item Songs
    film_metrics = film_df[['Category', 'Body_Face_Ratio', 'Skin_Exposure_Pct']].copy()
    item_metrics = merged_df[merged_df['Visual_Score'].notna()][['Body_Face_Ratio', 'Skin_Exposure_Pct']].copy()
    item_metrics['Category'] = 'Item Song'
    
    # FIX: ignore_index=True to avoid duplicate index errors
    combined_metrics = pd.concat([film_metrics, item_metrics], ignore_index=True)
    
    # Plot 1: Body-Face Ratio
    plt.figure(figsize=(10, 6))
    sns.barplot(data=combined_metrics, x='Category', y='Body_Face_Ratio', palette='viridis')
    plt.title('Body-to-Face Ratio: Films vs Item Songs', fontsize=14, fontweight='bold')
    plt.ylabel('Body-to-Face Ratio (Higher = More Objectification)')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig('data/comparison_body_face.png', dpi=300)
    
    # Plot 2: Skin Exposure
    plt.figure(figsize=(10, 6))
    sns.barplot(data=combined_metrics, x='Category', y='Skin_Exposure_Pct', palette='magma')
    plt.title('Skin Exposure: Films vs Item Songs', fontsize=14, fontweight='bold')
    plt.ylabel('Skin Exposure %')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig('data/comparison_skin_exposure.png', dpi=300)
    
    # Plot 3: VIBE Score vs Empowerment Score Distribution
    film_scores = film_df[['Category', 'Empowerment_Score']].rename(columns={'Empowerment_Score': 'Score'})
    item_scores = merged_df[['VIBE_Score']].copy()
    item_scores['Category'] = 'Item Song'
    item_scores = item_scores.rename(columns={'VIBE_Score': 'Score'})
    
    # FIX: ignore_index=True
    combined_scores = pd.concat([film_scores, item_scores], ignore_index=True)
    
    plt.figure(figsize=(12, 6))
    sns.boxplot(data=combined_scores, x='Category', y='Score', palette='Set2')
    plt.title('Empowerment/VIBE Score Distribution', fontsize=14, fontweight='bold')
    plt.ylabel('Score (0-100, Higher = Better)')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig('data/comparison_scores.png', dpi=300)
    
    # Plot 4: Gaze Score vs Visual Score (Item Songs)
    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=merged_df, x='Visual_Score', y='Comment_Score', size='Total_Comments', sizes=(20, 200))
    plt.title('Item Songs: Visual vs Comment Scores', fontsize=14, fontweight='bold')
    plt.xlabel('Visual Score (AI)')
    plt.ylabel('Comment Score (Audience)')
    plt.tight_layout()
    plt.savefig('data/item_song_correlation.png', dpi=300)
    
    print("Charts generated.")

if __name__ == "__main__":
    main()
