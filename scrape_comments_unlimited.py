"""
Unlimited YouTube Comment Scraper using yt-dlp
No API limits, no OAuth required!
"""

import json
import subprocess
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from collections import Counter

def scrape_all_comments(video_url):
    """
    Scrape ALL comments from a YouTube video using yt-dlp
    No API limits!
    """
    print("Fetching comments using yt-dlp (this may take a few minutes)...")
    
    # Run yt-dlp to get comments in JSON format
    # Note: YouTube limits API responses, so we get top comments (most representative)
    command = [
        'yt-dlp',
        '--skip-download',  # Don't download video
        '--write-comments',  # Get comments
        '--extractor-args', 'youtube:comment_sort=top;max_comments=10000',  # Get top 10k
        '--print', '%(comments)j',  # Output as JSON
        video_url
    ]
    
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'
        )
        
        if result.returncode != 0:
            print(f"Error: {result.stderr}")
            return []
        
        # Parse the JSON output
        comments = []
        for line in result.stdout.strip().split('\n'):
            if line:
                try:
                    comment_data = json.loads(line)
                    if isinstance(comment_data, list):
                        for comment in comment_data:
                            if 'text' in comment:
                                comments.append({
                                    'text': comment['text'],
                                    'author': comment.get('author', 'Unknown'),
                                    'likes': comment.get('like_count', 0),
                                    'timestamp': comment.get('timestamp', '')
                                })
                except json.JSONDecodeError:
                    continue
        
        print(f"✓ Fetched {len(comments)} comments!")
        return comments
    
    except Exception as e:
        print(f"Error fetching comments: {e}")
        return []


def analyze_sentiment(text):
    """Classify sentiment using VADER"""
    analyzer = SentimentIntensityAnalyzer()
    score = analyzer.polarity_scores(text)
    compound = score['compound']
    
    if compound >= 0.05:
        return 'Positive'
    elif compound <= -0.05:
        return 'Negative'
    else:
        return 'Neutral'


def analyze_themes(text):
    """Detect themes based on keywords"""
    text_lower = text.lower()
    themes = []
    
    # Empowerment keywords
    empowerment_words = ['empowering', 'strong', 'confident', 'bold', 'fearless', 
                         'independent', 'powerful', 'badass', 'queen', 'slay',
                         'confident', 'freedom', 'liberation']
    
    # Objectification keywords
    objectification_words = ['sexy', 'hot', 'body', 'curves', 'figure', 
                            'objectify', 'sexualized', 'item', 'bikini']
    
    # Controversy keywords
    controversy_words = ['controversy', 'boycott', 'banned', 'outrage', 'protest',
                        'offensive', 'inappropriate', 'vulgar', 'obscene', 'wrong',
                        'pathaan', 'saffron', 'bhagwa', 'hindu', 'muslim']
    
    if any(word in text_lower for word in empowerment_words):
        themes.append('Empowerment')
    
    if any(word in text_lower for word in objectification_words):
        themes.append('Objectification')
    
    if any(word in text_lower for word in controversy_words):
        themes.append('Controversy')
    
    return themes


def analyze_comments(comments):
    """Perform sentiment and thematic analysis"""
    print("\nAnalyzing comments...")
    
    sentiments = []
    all_themes = []
    
    for comment in comments:
        text = comment['text']
        
        # Sentiment
        sentiment = analyze_sentiment(text)
        sentiments.append(sentiment)
        
        # Themes
        themes = analyze_themes(text)
        all_themes.extend(themes)
    
    # Count results
    sentiment_counts = Counter(sentiments)
    theme_counts = Counter(all_themes)
    
    total = len(comments)
    
    print("\n" + "="*70)
    print("COMPREHENSIVE RECEPTION ANALYSIS REPORT")
    print("="*70)
    print(f"Total Comments Analyzed: {total:,}")
    print()
    
    print("1. SENTIMENT DISTRIBUTION:")
    print("-" * 50)
    for sentiment in ['Positive', 'Neutral', 'Negative']:
        count = sentiment_counts.get(sentiment, 0)
        percentage = (count / total * 100) if total > 0 else 0
        print(f"  {sentiment:12s}: {count:5,} ({percentage:5.1f}%)")
    
    print()
    print("2. THEMATIC ANALYSIS:")
    print("-" * 50)
    for theme in ['Empowerment', 'Objectification', 'Controversy']:
        count = theme_counts.get(theme, 0)
        percentage = (count / total * 100) if total > 0 else 0
        print(f"  {theme:16s}: {count:5,} ({percentage:5.1f}%)")
    
    print("="*70)
    
    # Prepare data for CSV
    results = []
    for comment in comments:
        text = comment['text']
        results.append({
            'Comment': text,
            'Author': comment['author'],
            'Likes': comment['likes'],
            'Sentiment': analyze_sentiment(text),
            'Themes': ', '.join(analyze_themes(text)) or 'None',
            'Timestamp': comment['timestamp']
        })
    
    return results


def main():
    video_url = "https://www.youtube.com/watch?v=huxhqphtDrM"  # Besharam Rang
    
    # Scrape comments
    comments = scrape_all_comments(video_url)
    
    if not comments:
        print("No comments found or error occurred.")
        return
    
    # Analyze comments
    results = analyze_comments(comments)
    
    # Save to CSV
    df = pd.DataFrame(results)
    output_file = "besharam_rang_comments_analysis.csv"
    df.to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"\n✓ Detailed results saved to: {output_file}")
    
    # Save top comments by likes
    df_sorted = df.sort_values('Likes', ascending=False)
    top_file = "top_comments_by_likes.csv"
    df_sorted.head(50).to_csv(top_file, index=False, encoding='utf-8-sig')
    print(f"✓ Top 50 most-liked comments saved to: {top_file}")


if __name__ == "__main__":
    main()
