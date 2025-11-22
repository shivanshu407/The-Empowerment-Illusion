import pandas as pd

# Read the analysis file
df = pd.read_csv('besharam_rang_comments_analysis.csv')

# Filter for high-engagement comments (more than 10 likes)
popular_comments = df[df['Likes'] > 10].copy()

print('=== HIGH ENGAGEMENT COMMENTS (10+ likes) ===')
for _, row in popular_comments.head(20).iterrows():
    comment = row['Comment'][:120] + '...' if len(row['Comment']) > 120 else row['Comment']
    print(f"LIKES: {row['Likes']} | {comment}")
    print(f"SENTIMENT: {row['Sentiment']} | THEMES: {row['Themes']}")
    print('---')

# Get objectification-related comments
print('\n=== OBJECTIFICATION-RELATED COMMENTS ===')
obj_comments = df[df['Themes'].str.contains('Objectification', na=False)]
for _, row in obj_comments.head(15).iterrows():
    print(f"LIKES: {row['Likes']} | {row['Comment']}")
    print(f"SENTIMENT: {row['Sentiment']}")
    print('---')

# Get controversial comments
print('\n=== CONTROVERSY-RELATED COMMENTS ===')
controversial = df[df['Themes'].str.contains('Controversy', na=False)]
for _, row in controversial.head(10).iterrows():
    print(f"LIKES: {row['Likes']} | {row['Comment']}")
    print(f"SENTIMENT: {row['Sentiment']}")
    print('---')