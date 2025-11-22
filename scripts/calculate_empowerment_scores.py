import pandas as pd
import numpy as np
import os

# Paths
METRICS_CSV = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/film_analysis_metrics.csv"
FILMS_CSV = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/vibe3_films_60.csv"
OUTPUT_CSV = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/empowerment_scores.csv"

def extract_film_title(filename):
    """Extract film title from filename"""
    # Remove trailer/clip suffix and extension
    name = filename.replace('_trailer.mp4', '').replace('.mp4', '')
    
    # Handle special cases
    if 'Atomic_Blonde_(Male_Proxy)' in name:
        return 'Atomic Blonde (Male Proxy)'
    
    # Replace underscores with spaces
    name = name.replace('_', ' ')
    
    # Clean up clip descriptions
    clip_parts = ['Train scene', 'Church scene', 'Family drama', 'London reunion',
                  'Opera scene', 'Shopping montage', 'Rain kiss', 'Summer romance']
    for part in clip_parts:
        name = name.replace(part, '').strip()
    
    return name

def calculate_empowerment_score(row):
    """
    Calculate composite empowerment score (0-100)
    Lower scores = more objectification/male gaze
    Higher scores = more empowerment
    """
    
    # Visual Metrics (40 points)
    # Lower body/face ratio is better (focus on face/person, not body)
    # Normalize ratio: typical range 1.5-4.5
    body_face_ratio = row['Body_Face_Ratio']
    ratio_score = max(0, 100 - ((body_face_ratio - 1.5) / 3.0) * 100)
    ratio_score = min(100, ratio_score)
    
    # Lower skin exposure is better for empowerment
    # Normalize: typical range 0-40%
    skin_exposure = row['Skin_Exposure_Pct']
    skin_score = max(0, 100 - (skin_exposure / 40.0) * 100)
    
    visual_score = (ratio_score * 0.6 + skin_score * 0.4) * 0.4
    
    # Category Bonus (30 points)
    category = row['Category']
    if category == 'Empowered_Female_Lead':
        category_score = 30
    elif category == 'Male_Action_Hero':
        category_score = 15  # Control group
    else:  # Traditional Female Lead
        category_score = 10
    
    # Director/Writer Gender Bonus (15 points)
    gender_score = 0
    if row['Director_Gender'] == 'Female':
        gender_score += 7.5
    if row['Writer_Gender'] == 'Female':
        gender_score += 7.5
    
    # Marketing Claim Penalty (15 points)
    # If marketed as "empowered" but has high objectification, penalty applies
    marketing = row['Empowerment_Marketing']
    if marketing == 'High' and skin_exposure > 20:
        marketing_score = 0  # Marketing-reality gap
    elif marketing == 'High':
        marketing_score = 15
    elif marketing == 'Medium':
        marketing_score = 10
    else:
        marketing_score = 5
    
    # Total Score
    total_score = visual_score + category_score + gender_score + marketing_score
    
    return min(100, max(0, total_score))

def main():
    # Load data
    metrics_df = pd.read_csv(METRICS_CSV)
    films_df = pd.read_csv(FILMS_CSV)
    
    print("=" * 70)
    print("VIBE 3.0: EMPOWERMENT SCORE CALCULATION")
    print("=" * 70)
    
    # Extract film titles from filenames
    metrics_df['Film_Title'] = metrics_df['Filename'].apply(extract_film_title)
    
    # Merge with film metadata
    merged_df = metrics_df.merge(
        films_df,
        left_on='Film_Title',
        right_on='Title',
        how='left'
    )
    
    # Calculate empowerment scores
    merged_df['Empowerment_Score'] = merged_df.apply(calculate_empowerment_score, axis=1)
    
    # Sort by empowerment score
    merged_df_sorted = merged_df.sort_values('Empowerment_Score', ascending=False)
    
    # Display results
    print("\n📊 TOP 10 MOST EMPOWERED FILMS:")
    print("-" * 70)
    for idx, row in merged_df_sorted.head(10).iterrows():
        print(f"{row['Empowerment_Score']:.1f} - {row['Title']} ({row['Category']}, {row['Country']})")
    
    print("\n⚠️  BOTTOM 10 MOST OBJECTIFIED FILMS:")
    print("-" * 70)
    for idx, row in merged_df_sorted.tail(10).iterrows():
        print(f"{row['Empowerment_Score']:.1f} - {row['Title']} ({row['Category']}, {row['Country']})")
    
    # Category averages
    print("\n📈 AVERAGE SCORES BY CATEGORY:")
    print("-" * 70)
    category_avg = merged_df.groupby('Category')['Empowerment_Score'].mean().sort_values(ascending=False)
    for cat, score in category_avg.items():
        print(f"{cat:30s}: {score:.1f}/100")
    
    # Country comparison
    print("\n🌍 AVERAGE SCORES BY COUNTRY:")
    print("-" * 70)
    country_avg = merged_df.groupby('Country')['Empowerment_Score'].mean().sort_values(ascending=False)
    for country, score in country_avg.items():
        print(f"{country:30s}: {score:.1f}/100")
    
    # Gender impact
    print("\n👥 IMPACT OF DIRECTOR GENDER:")
    print("-" * 70)
    gender_avg = merged_df.groupby('Director_Gender')['Empowerment_Score'].mean().sort_values(ascending=False)
    for gender, score in gender_avg.items():
        print(f"{gender:30s}: {score:.1f}/100")
    
    # Save results
    output_cols = ['Title', 'Category', 'Country', 'Year', 'Director_Gender', 'Writer_Gender',
                   'Empowerment_Marketing', 'Body_Face_Ratio', 'Skin_Exposure_Pct', 
                   'Empowerment_Score', 'Source', 'Filename']
    merged_df[output_cols].to_csv(OUTPUT_CSV, index=False)
    
    print("\n" + "=" * 70)
    print(f"✅ Empowerment scores saved to: {OUTPUT_CSV}")
    print("=" * 70)

if __name__ == "__main__":
    main()
