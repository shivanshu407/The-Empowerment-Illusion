import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load data
df = pd.read_csv('data/empowerment_scores.csv')

# Set style
sns.set_style("whitegrid")
plt.rcParams['font.family'] = 'sans-serif'

# Figure 1: Category Boxplot
plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x='Category', y='Empowerment_Score', palette='Set2')
plt.title('Empowerment Score Distribution by Category', fontsize=16, fontweight='bold')
plt.xlabel('Category', fontsize=12)
plt.ylabel('Empowerment Score (0-100)', fontsize=12)
plt.xticks(rotation=15, ha='right')
plt.tight_layout()
plt.savefig('data/category_boxplot.png', dpi=300, bbox_inches='tight')
print('✓ Saved: data/category_boxplot.png')
plt.close()

# Figure 2: Top 10 Films
top10 = df.nlargest(10, 'Empowerment_Score')
fig, ax = plt.subplots(figsize=(10, 6))
colors = ['#2A9D8F' if score > 70 else '#F4A261' for score in top10['Empowerment_Score']]
bars = ax.barh(range(len(top10)), top10['Empowerment_Score'], color=colors)
ax.set_yticks(range(len(top10)))
ax.set_yticklabels(top10['Title'])
ax.set_xlabel('Empowerment Score', fontsize=12)
ax.set_title('Top 10 Most Empowered Films', fontsize=16, fontweight='bold')
ax.invert_yaxis()
for i, v in enumerate(top10['Empowerment_Score']):
    ax.text(v + 0.5, i, f'{v:.1f}', va='center')
plt.tight_layout()
plt.savefig('data/top10_films.png', dpi=300, bbox_inches='tight')
print('✓ Saved: data/top10_films.png')
plt.close()

# Figure 3: Director Gender Impact
director_stats = df.groupby('Director_Gender')['Empowerment_Score'].agg(['mean', 'std', 'count']).reset_index()
fig, ax = plt.subplots(figsize=(8, 6))
bars = ax.bar(director_stats['Director_Gender'], director_stats['mean'], 
              yerr=director_stats['std'], capsize=5, color=['#E76F51', '#2A9D8F'])
ax.set_ylabel('Average Empowerment Score', fontsize=12)
ax.set_xlabel('Director Gender', fontsize=12)
ax.set_title('Impact of Director Gender on Empowerment Score', fontsize=16, fontweight='bold')
for i, (idx, row) in enumerate(director_stats.iterrows()):
    ax.text(i, row['mean'] + row['std'] + 2, f"n={int(row['count'])}", ha='center', fontsize=10)
plt.tight_layout()
plt.savefig('data/director_gender_impact.png', dpi=300, bbox_inches='tight')
print('✓ Saved: data/director_gender_impact.png')
plt.close()

# Figure 4: Scatter Plot
fig, ax = plt.subplots(figsize=(10, 7))
categories = df['Category'].unique()
colors_map = {'Empowered_Female_Lead': '#2A9D8F', 'Traditional_Female_Lead': '#E76F51', 'Male_Action_Hero': '#264653'}
for cat in categories:
    cat_data = df[df['Category'] == cat]
    ax.scatter(cat_data['Body_Face_Ratio'], cat_data['Skin_Exposure_Pct'], 
               s=cat_data['Empowerment_Score']*3, alpha=0.6, label=cat, 
               color=colors_map.get(cat, '#999'))
ax.set_xlabel('Body-to-Face Ratio', fontsize=12)
ax.set_ylabel('Skin Exposure (%)', fontsize=12)
ax.set_title('Visual Metrics: Body-to-Face Ratio vs Skin Exposure\n(Bubble size = Empowerment Score)', 
             fontsize=14, fontweight='bold')
ax.legend(loc='upper right')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('data/visual_metrics_scatter.png', dpi=300, bbox_inches='tight')
print('✓ Saved: data/visual_metrics_scatter.png')
plt.close()

print('\n✅ All charts generated successfully!')
