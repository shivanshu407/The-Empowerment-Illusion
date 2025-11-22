"""
Twitter/X Data Collection using snscrape - VIBE Project
=======================================================
Alternative Twitter data collector using snscrape library.
No authentication required - scrapes public data only.

Usage:
    python collect_twitter_snscrape.py

Requirements:
    - snscrape library (already installed)
"""

import snscrape.modules.twitter as sntwitter
import pandas as pd
import json
import os
from datetime import datetime
from typing import List, Dict


class TwitterSnscrapeCollector:
    """Collects tweets using snscrape - no authentication required."""
    
    def __init__(self):
        self.tweets_data = []
        
    def search_tweets(self, query: str, max_results: int = 500, since_date: str = None):
        """
        Search for tweets using snscrape.
        
        Args:
            query: Search query (e.g., 'Besharam Rang')
            max_results: Maximum number of tweets to collect
            since_date: Optional date filter (YYYY-MM-DD format)
        
        Returns:
            List of tweet dictionaries
        """
        print(f"🔍 Searching for: '{query}'")
        print(f"   Target: {max_results} tweets")
        
        tweets = []
        
        # Build search query with date filter if provided
        if since_date:
            search_query = f"{query} since:{since_date}"
        else:
            search_query = query
        
        try:
            # Use TwitterSearchScraper to get tweets
            for i, tweet in enumerate(sntwitter.TwitterSearchScraper(search_query).get_items()):
                if i >= max_results:
                    break
                
                # Extract tweet data
                tweet_data = {
                    'tweet_id': tweet.id,
                    'date': tweet.date.strftime('%Y-%m-%d %H:%M:%S') if tweet.date else None,
                    'text': tweet.rawContent,
                    'username': tweet.user.username,
                    'display_name': tweet.user.displayname,
                    'followers': tweet.user.followersCount,
                    'retweet_count': tweet.retweetCount,
                    'like_count': tweet.likeCount,
                    'reply_count': tweet.replyCount,
                    'quote_count': tweet.quoteCount,
                    'language': tweet.lang,
                    'is_retweet': hasattr(tweet, 'retweetedTweet') and tweet.retweetedTweet is not None,
                    'has_media': tweet.media is not None and len(tweet.media) > 0 if hasattr(tweet, 'media') else False,
                    'url': tweet.url,
                    'view_count': tweet.viewCount if hasattr(tweet, 'viewCount') else None,
                }
                
                tweets.append(tweet_data)
                
                # Progress update
                if (i + 1) % 50 == 0:
                    print(f"   📊 Collected {i + 1}/{max_results} tweets...")
            
            print(f"✅ Collected {len(tweets)} tweets for '{query}'")
            return tweets
            
        except Exception as e:
            print(f"❌ Error searching for '{query}': {e}")
            return tweets
    
    def collect_besharam_rang_data(self):
        """
        Main collection function for 'Besharam Rang' data.
        Searches multiple query variations.
        """
        print("\n" + "="*60)
        print("🎬 BESHARAM RANG - Twitter/X Data Collection (snscrape)")
        print("="*60 + "\n")
        
        # Multiple search queries to capture different conversations
        queries = [
            'Besharam Rang',
            '#BesharamRang',
            'Besharam Rang Pathaan',
            'Besharam Rang song',
            'Besharam Rang Deepika',
        ]
        
        all_tweets = []
        
        # Date filter - collect tweets from 2022 onwards (when song released)
        since_date = "2022-12-01"  # Pathaan promotional period
        
        for query in queries:
            print(f"\n📌 Query: {query}")
            print("-" * 60)
            
            # Collect tweets for each query
            tweets = self.search_tweets(query, max_results=100, since_date=since_date)
            all_tweets.extend(tweets)
        
        # Remove duplicates based on tweet_id
        unique_tweets = {t['tweet_id']: t for t in all_tweets}.values()
        self.tweets_data = list(unique_tweets)
        
        print(f"\n✅ Collection Complete!")
        print(f"   📊 Total Unique Tweets: {len(self.tweets_data)}")
    
    def save_data(self, output_dir: str = '.'):
        """Save collected data to CSV files."""
        print(f"\n💾 Saving data...")
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        if not self.tweets_data:
            print("   ⚠️  No data to save!")
            return
        
        # Convert to DataFrame
        df = pd.DataFrame(self.tweets_data)
        
        # Sort by date (most recent first)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date', ascending=False)
        
        # Save main tweets file
        tweets_file = os.path.join(output_dir, 'besharam_rang_twitter_snscrape.csv')
        df.to_csv(tweets_file, index=False, encoding='utf-8-sig')
        print(f"   ✅ Tweets saved: {tweets_file}")
        
        # Save metadata
        metadata = {
            'collection_date': datetime.now().isoformat(),
            'collection_method': 'snscrape',
            'total_tweets': len(self.tweets_data),
            'date_range': {
                'earliest': df['date'].min().strftime('%Y-%m-%d') if not df.empty else None,
                'latest': df['date'].max().strftime('%Y-%m-%d') if not df.empty else None
            },
            'queries_used': [
                'Besharam Rang',
                '#BesharamRang',
                'Besharam Rang Pathaan',
                'Besharam Rang song',
                'Besharam Rang Deepika',
            ],
            'statistics': {
                'total_likes': int(df['like_count'].sum()),
                'total_retweets': int(df['retweet_count'].sum()),
                'total_replies': int(df['reply_count'].sum()),
                'avg_likes': float(df['like_count'].mean()),
                'unique_users': int(df['username'].nunique())
            }
        }
        
        metadata_file = os.path.join(output_dir, 'twitter_snscrape_metadata.json')
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        print(f"   ✅ Metadata saved: {metadata_file}")
        
        # Print statistics
        print(f"\n📊 Collection Statistics:")
        print(f"   Total Tweets: {len(self.tweets_data)}")
        print(f"   Date Range: {metadata['date_range']['earliest']} to {metadata['date_range']['latest']}")
        print(f"   Unique Users: {metadata['statistics']['unique_users']}")
        print(f"   Total Likes: {metadata['statistics']['total_likes']:,}")
        print(f"   Total Retweets: {metadata['statistics']['total_retweets']:,}")
        print(f"   Avg Engagement: {metadata['statistics']['avg_likes']:.1f} likes/tweet")
        
        print(f"\n🎉 All data saved successfully!")
        return tweets_file


def main():
    """Main execution function."""
    print("🐦 Twitter/X Data Collector (snscrape) - VIBE Project")
    print("=" * 60)
    print("ℹ️  This method scrapes public data without authentication")
    print("=" * 60)
    
    try:
        # Initialize collector
        collector = TwitterSnscrapeCollector()
        
        # Collect data
        collector.collect_besharam_rang_data()
        
        # Save data
        collector.save_data()
        
        print("\n" + "="*60)
        print("✅ Twitter/X Data Collection Complete!")
        print("="*60)
        print("\n📊 Next Steps:")
        print("   1. Run: python analyze_twitter_sentiment.py")
        print("      (Update the filename to: besharam_rang_twitter_snscrape.csv)")
        print("   2. Compare with YouTube comments")
        print("   3. Generate comparative visualizations")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Collection interrupted by user")
    except Exception as e:
        print(f"\n❌ Error occurred: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
