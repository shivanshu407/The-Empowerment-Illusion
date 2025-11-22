"""merge_and_analyze_comments.py
Comprehensive comment analysis pipeline:
1. Merge all JSONL files (preserving duplicates for frequency analysis)
2. Enrich with sentiment and themes
3. Generate detailed statistics and visualizations
4. Create summary reports
"""
import json
from pathlib import Path
from collections import Counter, defaultdict
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import csv

# Theme keywords
THEME_KEYWORDS = {
    'Empowerment': ['empower', 'empowering', 'strong', 'confident', 'bold', 'fearless', 
                    'independent', 'powerful', 'queen', 'slay', 'liberation', 'freedom'],
    'Objectification': ['sexy', 'hot', 'body', 'curves', 'figure', 'objectify', 
                        'sexual', 'bikini', 'looks', 'physique'],
    'Controversy': ['controversy', 'boycott', 'ban', 'banned', 'outrage', 'protest', 
                    'offensive', 'vulgar', 'obscene', 'pathaan', 'saffron', 'bhagwa', 
                    'hindu', 'muslim']
}

def detect_themes(text):
    """Detect themes in comment text."""
    tl = text.lower()
    found = []
    for theme, words in THEME_KEYWORDS.items():
        if any(w in tl for w in words):
            found.append(theme)
    return found

def get_sentiment(analyzer, text):
    """Get sentiment label from text."""
    score = analyzer.polarity_scores(text)['compound']
    if score >= 0.05:
        return 'Positive'
    elif score <= -0.05:
        return 'Negative'
    else:
        return 'Neutral'

def load_jsonl(filepath):
    """Load comments from JSONL file."""
    comments = []
    if not filepath.exists():
        return comments
    
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    comments.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    return comments

def merge_all_comments():
    """Merge all JSONL files, preserving duplicates."""
    print("="*60)
    print("MERGING ALL COMMENT FILES")
    print("="*60)
    
    all_files = [
        'sample_youtube_no_api.jsonl',
        'yt_scroll_run1.jsonl',
        'yt_scroll_test_raw.jsonl',
        'yt_scroll_test_unique.jsonl',
        'yt_batch_top_5k.jsonl',
        'yt_batch_new_10k.jsonl',
        'yt_scroll_all_comments.jsonl'  # Will be empty initially but will grow
    ]
    
    all_comments = []
    for filename in all_files:
        filepath = Path(filename)
        comments = load_jsonl(filepath)
        if comments:
            print(f"✓ {filename}: {len(comments)} comments")
            all_comments.extend(comments)
        else:
            print(f"  {filename}: Not found or empty")
    
    print(f"\nTotal comments loaded: {len(all_comments)}")
    return all_comments

def enrich_comments(comments):
    """Add sentiment and themes to comments that don't have them."""
    print("\n" + "="*60)
    print("ENRICHING COMMENTS WITH SENTIMENT & THEMES")
    print("="*60)
    
    analyzer = SentimentIntensityAnalyzer()
    enriched = []
    
    for i, comment in enumerate(comments):
        # Normalize comment structure
        text = comment.get('text', '')
        if not text:
            continue
            
        enriched_comment = {
            'text': text,
            'author': comment.get('author', 'Unknown'),
            'likes': comment.get('likes', 0),
            'published': comment.get('published', ''),
            'id': comment.get('id', ''),
            'sentiment': comment.get('sentiment') or get_sentiment(analyzer, text),
            'themes': comment.get('themes', '') or ','.join(detect_themes(text))
        }
        enriched.append(enriched_comment)
        
        if (i + 1) % 1000 == 0:
            print(f"  Processed {i + 1} comments...")
    
    print(f"✓ Enriched {len(enriched)} comments")
    return enriched

def analyze_comments(comments):
    """Generate comprehensive statistics."""
    print("\n" + "="*60)
    print("COMPREHENSIVE ANALYSIS")
    print("="*60)
    
    total = len(comments)
    
    # Sentiment distribution
    sentiment_counts = Counter(c['sentiment'] for c in comments)
    
    # Theme distribution
    theme_counts = defaultdict(int)
    for c in comments:
        themes = c['themes'].split(',') if c['themes'] else []
        for theme in themes:
            if theme:
                theme_counts[theme] += 1
    
    # Sentiment × Theme crosstab
    sentiment_theme_matrix = defaultdict(lambda: defaultdict(int))
    for c in comments:
        sent = c['sentiment']
        themes = c['themes'].split(',') if c['themes'] else ['None']
        for theme in themes:
            sentiment_theme_matrix[theme][sent] += 1
    
    # Engagement metrics
    total_likes = sum(c['likes'] for c in comments)
    avg_likes = total_likes / total if total > 0 else 0
    
    # Top comments by likes
    top_comments = sorted(comments, key=lambda x: x['likes'], reverse=True)[:10]
    
    # Engagement-weighted sentiment
    weighted_sentiment = defaultdict(int)
    for c in comments:
        weighted_sentiment[c['sentiment']] += c['likes']
    
    print(f"\nTotal Comments: {total:,}")
    print(f"Total Likes: {total_likes:,}")
    print(f"Average Likes per Comment: {avg_likes:.2f}")
    
    print("\n--- SENTIMENT DISTRIBUTION ---")
    for sent, count in sorted(sentiment_counts.items()):
        pct = (count / total * 100) if total > 0 else 0
        print(f"{sent:8s}: {count:6,} ({pct:5.2f}%)")
    
    print("\n--- THEME DISTRIBUTION ---")
    for theme, count in sorted(theme_counts.items()):
        pct = (count / total * 100) if total > 0 else 0
        print(f"{theme:15s}: {count:6,} ({pct:5.2f}%)")
    
    print("\n--- SENTIMENT × THEME CROSSTAB ---")
    print(f"{'Theme':<15} {'Positive':<10} {'Negative':<10} {'Neutral':<10}")
    print("-" * 50)
    for theme in sorted(sentiment_theme_matrix.keys()):
        pos = sentiment_theme_matrix[theme]['Positive']
        neg = sentiment_theme_matrix[theme]['Negative']
        neu = sentiment_theme_matrix[theme]['Neutral']
        print(f"{theme:<15} {pos:<10} {neg:<10} {neu:<10}")
    
    print("\n--- ENGAGEMENT-WEIGHTED SENTIMENT ---")
    total_weighted = sum(weighted_sentiment.values())
    for sent in ['Positive', 'Negative', 'Neutral']:
        count = weighted_sentiment[sent]
        pct = (count / total_weighted * 100) if total_weighted > 0 else 0
        print(f"{sent:8s}: {count:8,} likes ({pct:5.2f}%)")
    
    print("\n--- TOP 10 COMMENTS BY LIKES ---")
    for i, c in enumerate(top_comments, 1):
        text_preview = c['text'][:70] + '...' if len(c['text']) > 70 else c['text']
        print(f"{i}. [{c['likes']:6,} likes] {c['sentiment']:8s} | {text_preview}")
    
    return {
        'total': total,
        'sentiment_counts': sentiment_counts,
        'theme_counts': theme_counts,
        'sentiment_theme_matrix': sentiment_theme_matrix,
        'total_likes': total_likes,
        'avg_likes': avg_likes,
        'top_comments': top_comments,
        'weighted_sentiment': weighted_sentiment
    }

def save_merged_data(comments, output_base='merged_comments'):
    """Save merged and enriched comments to JSONL and CSV."""
    print("\n" + "="*60)
    print("SAVING MERGED DATA")
    print("="*60)
    
    # Save JSONL
    jsonl_path = Path(f"{output_base}.jsonl")
    with open(jsonl_path, 'w', encoding='utf-8') as f:
        for comment in comments:
            f.write(json.dumps(comment, ensure_ascii=False) + '\n')
    print(f"✓ Saved {len(comments)} comments to {jsonl_path}")
    
    # Save CSV
    csv_path = Path(f"{output_base}.csv")
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['text', 'author', 'likes', 'published', 'sentiment', 'themes', 'id'])
        writer.writeheader()
        writer.writerows(comments)
    print(f"✓ Saved {len(comments)} comments to {csv_path}")

def save_summary_report(stats, output_file='analysis_summary.txt'):
    """Save analysis summary to text file."""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("="*60 + "\n")
        f.write("BESHARAM RANG YOUTUBE COMMENTS - ANALYSIS SUMMARY\n")
        f.write("="*60 + "\n\n")
        
        f.write(f"Total Comments Analyzed: {stats['total']:,}\n")
        f.write(f"Total Likes: {stats['total_likes']:,}\n")
        f.write(f"Average Likes per Comment: {stats['avg_likes']:.2f}\n\n")
        
        f.write("SENTIMENT DISTRIBUTION\n")
        f.write("-" * 40 + "\n")
        total = stats['total']
        for sent, count in sorted(stats['sentiment_counts'].items()):
            pct = (count / total * 100) if total > 0 else 0
            f.write(f"{sent:8s}: {count:6,} ({pct:5.2f}%)\n")
        
        f.write("\nTHEME DISTRIBUTION\n")
        f.write("-" * 40 + "\n")
        for theme, count in sorted(stats['theme_counts'].items()):
            pct = (count / total * 100) if total > 0 else 0
            f.write(f"{theme:15s}: {count:6,} ({pct:5.2f}%)\n")
        
        f.write("\nSENTIMENT × THEME CROSSTAB\n")
        f.write("-" * 40 + "\n")
        f.write(f"{'Theme':<15} {'Positive':<10} {'Negative':<10} {'Neutral':<10}\n")
        for theme in sorted(stats['sentiment_theme_matrix'].keys()):
            pos = stats['sentiment_theme_matrix'][theme]['Positive']
            neg = stats['sentiment_theme_matrix'][theme]['Negative']
            neu = stats['sentiment_theme_matrix'][theme]['Neutral']
            f.write(f"{theme:<15} {pos:<10} {neg:<10} {neu:<10}\n")
        
        f.write("\nENGAGEMENT-WEIGHTED SENTIMENT\n")
        f.write("-" * 40 + "\n")
        total_weighted = sum(stats['weighted_sentiment'].values())
        for sent in ['Positive', 'Negative', 'Neutral']:
            count = stats['weighted_sentiment'][sent]
            pct = (count / total_weighted * 100) if total_weighted > 0 else 0
            f.write(f"{sent:8s}: {count:8,} likes ({pct:5.2f}%)\n")
    
    print(f"✓ Saved summary report to {output_file}")

def main():
    print("\n" + "="*60)
    print("BESHARAM RANG YOUTUBE COMMENTS - COMPREHENSIVE ANALYSIS")
    print("="*60 + "\n")
    
    # Step 1: Merge all files
    all_comments = merge_all_comments()
    
    if not all_comments:
        print("\n⚠ No comments found to analyze!")
        return
    
    # Step 2: Enrich with sentiment/themes
    enriched_comments = enrich_comments(all_comments)
    
    # Step 3: Analyze
    stats = analyze_comments(enriched_comments)
    
    # Step 4: Save outputs
    save_merged_data(enriched_comments)
    save_summary_report(stats)
    
    print("\n" + "="*60)
    print("✓ ANALYSIS COMPLETE!")
    print("="*60)
    print("\nOutput files:")
    print("  - merged_comments.jsonl (all comments)")
    print("  - merged_comments.csv (all comments)")
    print("  - analysis_summary.txt (statistics)")

if __name__ == '__main__':
    main()
