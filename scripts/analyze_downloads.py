import os
import pandas as pd

# Get list of downloaded trailers
trailers_dir = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/trailers"
trailer_files = [f.replace('_trailer.mp4', '') for f in os.listdir(trailers_dir) if f.endswith('.mp4')]

# Load the full dataset
df = pd.read_csv(r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/vibe3_films_60.csv")

# Match downloaded films
df['Sanitized_Title'] = df['Title'].str.replace(' ', '_').str.replace('(', '').str.replace(')', '').str.replace(':', '')
successful = df[df['Sanitized_Title'].isin(trailer_files) | df['Title'].str.replace(' ', '_').isin(trailer_files)]

print("=== DOWNLOADED FILMS ANALYSIS ===\n")
print(f"Total Downloaded: {len(successful)}/60 films ({len(successful)/60*100:.1f}%)\n")

print("=" * 50)
print("BY CATEGORY:")
print("-" * 50)
category_counts = successful['Category'].value_counts()
for cat, count in category_counts.items():
    pct = count / len(successful) * 100
    print(f"{cat:30s}: {count:2d} ({pct:5.1f}%)")

print("\n" + "=" * 50)
print("BY COUNTRY:")
print("-" * 50)
country_counts = successful['Country'].value_counts()
for country, count in country_counts.items():
    pct = count / len(successful) * 100
    print(f"{country:30s}: {count:2d} ({pct:5.1f}%)")

print("\n" + "=" * 50)
print("BY DIRECTOR GENDER:")
print("-" * 50)
gender_counts = successful['Director_Gender'].value_counts()
for gender, count in gender_counts.items():
    pct = count / len(successful) * 100
    print(f"{gender:30s}: {count:2d} ({pct:5.1f}%)")

print("\n" + "=" * 50)
print("BY EMPOWERMENT MARKETING:")
print("-" * 50)
marketing_counts = successful['Empowerment_Marketing'].value_counts()
for level, count in marketing_counts.items():
    pct = count / len(successful) * 100
    print(f"{str(level):30s}: {count:2d} ({pct:5.1f}%)")

print("\n" + "=" * 50)
print("TIME SPAN:")
print("-" * 50)
print(f"Oldest Film: {successful['Year'].min()}")
print(f"Newest Film: {successful['Year'].max()}")
print(f"Span: {successful['Year'].max() - successful['Year'].min()} years")

print("\n" + "=" * 50)
print("BOX OFFICE RANGE (USD Millions):")
print("-" * 50)
print(f"Minimum: ${successful['Box_Office_USD_Millions'].min()}M")
print(f"Maximum: ${successful['Box_Office_USD_Millions'].max()}M")
print(f"Average: ${successful['Box_Office_USD_Millions'].mean():.1f}M")
print(f"Median:  ${successful['Box_Office_USD_Millions'].median():.1f}M")

print("\n" + "=" * 50)
print("DOWNLOADED FILMS BY CATEGORY:")
print("-" * 50)
for category in successful['Category'].unique():
    cat_films = successful[successful['Category'] == category]
    print(f"\n{category}:")
    for idx, row in cat_films.iterrows():
        print(f"  - {row['Title']} ({row['Year']}, {row['Country']}) - ${row['Box_Office_USD_Millions']}M")

print("\n" + "=" * 50)
print("ASSESSMENT:")
print("-" * 50)
ideal_per_category = 7
categories = successful['Category'].value_counts()
balanced = all(count >= 5 for count in categories.tolist())

if balanced:
    print("✅ BALANCED: Each category has at least 5 films")
else:
    print("⚠️  IMBALANCED: Some categories have fewer than 5 films")
    print(f"   Traditional Female Lead only has {categories.get('Traditional_Female_Lead', 0)} films")

india_count = len(successful[successful['Country'] == 'India'])
usa_count = len(successful[successful['Country'] == 'USA'])
cross_cultural = abs(india_count - usa_count) <= 3

if cross_cultural:
    print("✅ CROSS-CULTURAL: India and USA are well represented")
else:
    print(f"⚠️  SKEWED: India={india_count}, USA={usa_count}")

# Check if we have diversity in empowerment marketing
has_high = 'High' in successful['Empowerment_Marketing'].values
has_none = 'None' in successful['Empowerment_Marketing'].values or successful['Empowerment_Marketing'].isna().any()
has_medium = 'Medium' in successful['Empowerment_Marketing'].values

if has_high and has_none:
    print("✅ MARKETING DIVERSITY: Both heavily marketed and non-marketed films present")
else:
    print("⚠️  MARKETING HOMOGENEITY: Missing variety in marketing approaches")

# Save the successful films to a new CSV
output_path = r"c:/Users/SHIVANSHU/Desktop/VIBE Project/data/successful_downloads_20.csv"
successful.to_csv(output_path, index=False)
print(f"\n✅ Saved successful films list to: {output_path}")

print("\n" + "=" * 50)
print("VERDICT:")
print("-" * 50)
if balanced and cross_cultural:
    print("✅ OPTIMAL: Dataset is well-balanced and diverse")
else:
    print("⚠️  SUBOPTIMAL: Dataset has imbalances")
    print("   Recommendation: Add 3-4 Traditional Female Lead films")

