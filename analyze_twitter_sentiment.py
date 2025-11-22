"""
Twitter/X Sentiment Analysis for VIBE Project
=============================================
Analyzes sentiment in Twitter/X data about 'Besharam Rang'
and compares with YouTube comment analysis.

Usage:
    python analyze_twitter_sentiment.py
"""

import pandas as pd
import numpy as np
from textblob import TextBlob
import re
from collections import Counter
import json
from datetime import datetime
import os


class TwitterSentimentAnalyzer:
    """Sentiment analysis for Twitter/X data."""
    
    def __init__(self, twitter_data_file: str):
        """
        Initialize analyzer with Twitter data.
        
        Args:
            twitter_data_file: Path to Twitter CSV file
        """
        self.twitter_data_file = twitter_data_file
        self.df = None
        self.results = {}
        
    def load_data(self):
        """Load Twitter data from CSV."""
        print(f"📂 Loading Twitter data from: {self.twitter_data_file}")
        
        if not os.path.exists(self.twitter_data_file):
            raise FileNotFoundError(f"❌ File not found: {self.twitter_data_file}")
        
        self.df = pd.read_csv(self.twitter_data_file, encoding='utf-8-sig')
        print(f"✅ Loaded {len(self.df)} tweets/replies")
        
        # Display sample
        print("\n📝 Sample data:")
        print(self.df[['text', 'author']].head(3).to_string(index=False))
    
    def clean_text(self, text: str) -> str:
        """Clean tweet text for analysis."""
        if pd.isna(text):
            return ""
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        # Remove mentions
        text = re.sub(r'@\w+', '', text)
        # Remove hashtags (keep the word)
        text = re.sub(r'#(\w+)', r'\1', text)
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text.strip()
    
    def analyze_sentiment(self, text: str) -> dict:
        """
        Analyze sentiment of text using TextBlob.
        
        Returns:
            dict with polarity, subjectivity, and sentiment category
        """
        if not text:
            return {'polarity': 0.0, 'subjectivity': 0.0, 'sentiment': 'neutral'}
        
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Categorize sentiment
        if polarity > 0.1:
            sentiment = 'positive'
        elif polarity < -0.1:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        return {
            'polarity': polarity,
            'subjectivity': subjectivity,
            'sentiment': sentiment
        }
    
    def detect_critical_themes(self, text: str) -> dict:
        """
        Detect critical themes related to objectification and empowerment.
        
        Returns:
            dict with theme flags
        """
        text_lower = text.lower()
        
        # Objectification keywords
        objectification_keywords = [
            'objectif', 'sexuali', 'vulgar', 'obscene', 'inappropriate',
            'cheap', 'item', 'bold', '露骨', 'revealing', 'provocative'
        ]
        
        # Empowerment keywords
        empowerment_keywords = [
            'empower', 'confident', 'bold choice', 'her choice', 'agency',
            'freedom', 'expression', 'independent', 'strong'
        ]
        
        # Male gaze keywords
        male_gaze_keywords = [
            'male gaze', 'gaze', 'camera angle', 'shot', 'choreography',
            'direction', 'filmed', 'presented', 'showcas'
        ]
        
        # Body autonomy keywords
        body_autonomy_keywords = [
            'body', 'autonomy', 'consent', 'choice', 'right', 'control'
        ]
        
        return {
            'has_objectification': any(kw in text_lower for kw in objectification_keywords),
            'has_empowerment': any(kw in text_lower for kw in empowerment_keywords),
            'has_male_gaze': any(kw in text_lower for kw in male_gaze_keywords),
            'has_body_autonomy': any(kw in text_lower for kw in body_autonomy_keywords),
            'is_critical': any(kw in text_lower for kw in objectification_keywords + male_gaze_keywords)
        }
    
    def analyze_all(self):
        """Perform complete sentiment analysis on all tweets."""
        print("\n🔍 Analyzing Twitter sentiment...")
        
        # Clean text
        self.df['cleaned_text'] = self.df['text'].apply(self.clean_text)
        
        # Analyze sentiment
        sentiments = self.df['cleaned_text'].apply(self.analyze_sentiment)
        self.df['polarity'] = sentiments.apply(lambda x: x['polarity'])
        self.df['subjectivity'] = sentiments.apply(lambda x: x['subjectivity'])
        self.df['sentiment'] = sentiments.apply(lambda x: x['sentiment'])
        
        # Detect themes
        themes = self.df['cleaned_text'].apply(self.detect_critical_themes)
        self.df['has_objectification'] = themes.apply(lambda x: x['has_objectification'])
        self.df['has_empowerment'] = themes.apply(lambda x: x['has_empowerment'])
        self.df['has_male_gaze'] = themes.apply(lambda x: x['has_male_gaze'])
        self.df['has_body_autonomy'] = themes.apply(lambda x: x['has_body_autonomy'])
        self.df['is_critical'] = themes.apply(lambda x: x['is_critical'])
        
        print("✅ Sentiment analysis complete")
    
    def generate_statistics(self):
        """Generate comprehensive statistics."""
        print("\n📊 Generating statistics...")
        
        total = len(self.df)
        
        # Sentiment distribution
        sentiment_counts = self.df['sentiment'].value_counts()
        
        # Theme statistics
        objectification_count = self.df['has_objectification'].sum()
        empowerment_count = self.df['has_empowerment'].sum()
        male_gaze_count = self.df['has_male_gaze'].sum()
        critical_count = self.df['is_critical'].sum()
        
        # Engagement statistics (if available)
        if 'likes' in self.df.columns:
            avg_likes_by_sentiment = self.df.groupby('sentiment')['likes'].mean()
        else:
            avg_likes_by_sentiment = None
        
        self.results = {
            'total_items': total,
            'sentiment_distribution': {
                'positive': int(sentiment_counts.get('positive', 0)),
                'negative': int(sentiment_counts.get('negative', 0)),
                'neutral': int(sentiment_counts.get('neutral', 0)),
                'positive_pct': round(sentiment_counts.get('positive', 0) / total * 100, 2),
                'negative_pct': round(sentiment_counts.get('negative', 0) / total * 100, 2),
                'neutral_pct': round(sentiment_counts.get('neutral', 0) / total * 100, 2)
            },
            'critical_awareness': {
                'objectification_mentions': int(objectification_count),
                'empowerment_mentions': int(empowerment_count),
                'male_gaze_mentions': int(male_gaze_count),
                'critical_comments': int(critical_count),
                'critical_percentage': round(critical_count / total * 100, 2)
            },
            'average_polarity': round(self.df['polarity'].mean(), 4),
            'average_subjectivity': round(self.df['subjectivity'].mean(), 4),
            'engagement_by_sentiment': {
                str(k): round(v, 2) for k, v in avg_likes_by_sentiment.items()
            } if avg_likes_by_sentiment is not None else None
        }
        
        print("✅ Statistics generated")
        return self.results
    
    def print_summary(self):
        """Print analysis summary."""
        print("\n" + "="*60)
        print("📊 TWITTER SENTIMENT ANALYSIS SUMMARY")
        print("="*60)
        
        print(f"\n📈 Dataset: {self.results['total_items']} tweets/replies")
        
        print("\n💭 Sentiment Distribution:")
        print(f"   ✅ Positive: {self.results['sentiment_distribution']['positive']} "
              f"({self.results['sentiment_distribution']['positive_pct']}%)")
        print(f"   ❌ Negative: {self.results['sentiment_distribution']['negative']} "
              f"({self.results['sentiment_distribution']['negative_pct']}%)")
        print(f"   ⚪ Neutral:  {self.results['sentiment_distribution']['neutral']} "
              f"({self.results['sentiment_distribution']['neutral_pct']}%)")
        
        print("\n🎯 Critical Awareness:")
        print(f"   🔍 Objectification mentions: {self.results['critical_awareness']['objectification_mentions']}")
        print(f"   💪 Empowerment mentions: {self.results['critical_awareness']['empowerment_mentions']}")
        print(f"   👁️  Male gaze mentions: {self.results['critical_awareness']['male_gaze_mentions']}")
        print(f"   📝 Critical comments: {self.results['critical_awareness']['critical_comments']} "
              f"({self.results['critical_awareness']['critical_percentage']}%)")
        
        print("\n📉 Sentiment Metrics:")
        print(f"   Average Polarity: {self.results['average_polarity']}")
        print(f"   Average Subjectivity: {self.results['average_subjectivity']}")
        
        if self.results.get('engagement_by_sentiment'):
            print("\n👍 Engagement by Sentiment (Avg Likes):")
            for sent, likes in self.results['engagement_by_sentiment'].items():
                print(f"   {sent.capitalize()}: {likes}")
    
    def save_results(self, output_dir: str = '.'):
        """Save analysis results."""
        print(f"\n💾 Saving results...")
        
        os.makedirs(output_dir, exist_ok=True)
        
        # Save analyzed data with sentiment scores
        analyzed_file = os.path.join(output_dir, 'twitter_analyzed_with_sentiment.csv')
        self.df.to_csv(analyzed_file, index=False, encoding='utf-8-sig')
        print(f"   ✅ Analyzed data: {analyzed_file}")
        
        # Save critical comments
        critical_file = os.path.join(output_dir, 'twitter_critical_comments.csv')
        critical_df = self.df[self.df['is_critical']]
        critical_df.to_csv(critical_file, index=False, encoding='utf-8-sig')
        print(f"   ✅ Critical comments: {critical_file}")
        
        # Save statistics as JSON
        stats_file = os.path.join(output_dir, 'twitter_sentiment_statistics.json')
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2)
        print(f"   ✅ Statistics: {stats_file}")
        
        print("✅ All results saved!")


def compare_with_youtube(twitter_stats_file: str, youtube_stats_file: str):
    """
    Compare Twitter and YouTube sentiment statistics.
    
    Args:
        twitter_stats_file: Path to Twitter statistics JSON
        youtube_stats_file: Path to YouTube statistics JSON (if exists)
    """
    print("\n" + "="*60)
    print("🔄 TWITTER vs YOUTUBE COMPARISON")
    print("="*60)
    
    # Load Twitter stats
    with open(twitter_stats_file, 'r') as f:
        twitter_stats = json.load(f)
    
    # Try to load YouTube stats (if available)
    if os.path.exists(youtube_stats_file):
        with open(youtube_stats_file, 'r') as f:
            youtube_stats = json.load(f)
        
        print("\n📊 Platform Comparison:")
        print(f"\n{'Metric':<30} {'Twitter':<15} {'YouTube':<15}")
        print("-" * 60)
        print(f"{'Total Items':<30} {twitter_stats['total_items']:<15} {youtube_stats.get('total_items', 'N/A'):<15}")
        print(f"{'Positive %':<30} {twitter_stats['sentiment_distribution']['positive_pct']:<15} "
              f"{youtube_stats.get('sentiment_distribution', {}).get('positive_pct', 'N/A'):<15}")
        print(f"{'Negative %':<30} {twitter_stats['sentiment_distribution']['negative_pct']:<15} "
              f"{youtube_stats.get('sentiment_distribution', {}).get('negative_pct', 'N/A'):<15}")
        print(f"{'Critical Comments %':<30} {twitter_stats['critical_awareness']['critical_percentage']:<15} "
              f"{youtube_stats.get('critical_awareness', {}).get('critical_percentage', 'N/A'):<15}")
    else:
        print(f"\n⚠️  YouTube statistics not found at: {youtube_stats_file}")
        print("   Run YouTube analysis first to enable comparison")


def main():
    """Main execution function."""
    print("🐦 Twitter Sentiment Analyzer - VIBE Project")
    print("=" * 60)
    
    # File paths
    twitter_file = 'besharam_rang_twitter_all_2024.csv'
    output_dir = '.'
    
    # Check if Twitter data exists
    if not os.path.exists(twitter_file):
        print(f"\n❌ Twitter data not found: {twitter_file}")
        print("📝 Please run collect_twitter_data.py first")
        return
    
    # Analyze Twitter data
    analyzer = TwitterSentimentAnalyzer(twitter_file)
    analyzer.load_data()
    analyzer.analyze_all()
    analyzer.generate_statistics()
    analyzer.print_summary()
    analyzer.save_results(output_dir)
    
    # Compare with YouTube (if available)
    youtube_stats_file = 'youtube_sentiment_statistics.json'  # Adjust path if needed
    twitter_stats_file = 'twitter_sentiment_statistics.json'
    
    if os.path.exists(youtube_stats_file):
        compare_with_youtube(twitter_stats_file, youtube_stats_file)
    
    print("\n" + "="*60)
    print("✅ Twitter Sentiment Analysis Complete!")
    print("="*60)


if __name__ == "__main__":
    main()
