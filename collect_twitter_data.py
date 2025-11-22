"""
Twitter/X Data Collection Script for VIBE Project
================================================
Collects tweets and replies about 'Besharam Rang' from X (Twitter)
for comparative analysis with YouTube comments.

Usage:
    python collect_twitter_data.py

Requirements:
    - twikit library installed
    - Twitter account credentials in twitter_config.py
"""

import asyncio
import csv
import json
import os
from datetime import datetime
from typing import List, Dict
import pandas as pd

try:
    from twikit import Client
    from twikit.errors import TwitterException
except ImportError:
    print("❌ Error: twikit not installed. Run: pip install twikit")
    exit(1)

try:
    from twitter_config import (
        TWITTER_USERNAME, 
        TWITTER_EMAIL, 
        TWITTER_PASSWORD, 
        LANGUAGE,
        COOKIES_FILE
    )
except ImportError:
    print("❌ Error: twitter_config.py not found!")
    print("📝 Please create twitter_config.py with your Twitter credentials.")
    print("   See twitter_config.py for template.")
    exit(1)


class TwitterDataCollector:
    """Collects tweets and comments from X/Twitter for analysis."""
    
    def __init__(self):
        self.client = Client(LANGUAGE)
        self.data = []
        
    async def login(self):
        """Login to Twitter/X account."""
        print("🔐 Logging into Twitter/X...")
        
        # Try loading existing cookies first
        if os.path.exists(COOKIES_FILE):
            try:
                self.client.load_cookies(COOKIES_FILE)
                print("✅ Loaded existing session from cookies")
                return
            except Exception as e:
                print(f"⚠️  Cookie load failed: {e}")
                print("   Attempting fresh login...")
        
        # Fresh login
        try:
            await self.client.login(
                auth_info_1=TWITTER_USERNAME,
                auth_info_2=TWITTER_EMAIL,
                password=TWITTER_PASSWORD
            )
            # Save cookies for future use
            self.client.save_cookies(COOKIES_FILE)
            print("✅ Successfully logged in and saved session")
        except TwitterException as e:
            print(f"❌ Login failed: {e}")
            print("\n💡 Troubleshooting tips:")
            print("   1. Check your credentials in twitter_config.py")
            print("   2. Make sure your account isn't locked/suspended")
            print("   3. Try using email instead of username (or vice versa)")
            print("   4. Delete twitter_cookies.json and try again")
            raise
    
    async def search_tweets(self, query: str, count: int = 100, 
                           search_type: str = 'Latest') -> List[Dict]:
        """
        Search for tweets matching a query.
        
        Args:
            query: Search query (e.g., 'Besharam Rang')
            count: Number of tweets to collect
            search_type: 'Latest' or 'Top'
        
        Returns:
            List of tweet dictionaries
        """
        print(f"🔍 Searching for tweets: '{query}' (Type: {search_type})")
        
        tweets_data = []
        try:
            # Initial search
            tweets = await self.client.search_tweet(query, search_type, count=40)
            
            collected = 0
            while collected < count:
                for tweet in tweets:
                    if collected >= count:
                        break
                    
                    tweet_info = {
                        'tweet_id': tweet.id,
                        'text': tweet.text,
                        'author': tweet.user.name,
                        'author_handle': tweet.user.screen_name,
                        'author_followers': tweet.user.followers_count,
                        'created_at': tweet.created_at,
                        'likes': tweet.favorite_count,
                        'retweets': tweet.retweet_count,
                        'replies_count': tweet.reply_count if hasattr(tweet, 'reply_count') else 0,
                        'views': tweet.view_count if hasattr(tweet, 'view_count') else 0,
                        'lang': tweet.lang if hasattr(tweet, 'lang') else 'unknown',
                        'is_reply': tweet.in_reply_to_status_id is not None,
                        'has_media': len(tweet.media) > 0 if hasattr(tweet, 'media') else False,
                    }
                    tweets_data.append(tweet_info)
                    collected += 1
                
                # Get more tweets if available
                if collected < count:
                    try:
                        tweets = await tweets.next()
                        print(f"   📊 Collected {collected}/{count} tweets...")
                    except Exception:
                        print(f"   ⚠️  Reached end of available tweets ({collected} collected)")
                        break
            
            print(f"✅ Collected {len(tweets_data)} tweets")
            return tweets_data
            
        except TwitterException as e:
            print(f"❌ Search failed: {e}")
            return tweets_data
    
    async def get_tweet_replies(self, tweet_id: str, max_replies: int = 50) -> List[Dict]:
        """
        Get replies/comments for a specific tweet.
        
        Args:
            tweet_id: Tweet ID to get replies for
            max_replies: Maximum number of replies to collect
        
        Returns:
            List of reply dictionaries
        """
        replies_data = []
        
        try:
            # Get tweet with replies
            tweet = await self.client.get_tweet_by_id(tweet_id)
            
            if hasattr(tweet, 'replies') and tweet.replies:
                collected = 0
                for reply in tweet.replies:
                    if collected >= max_replies:
                        break
                    
                    reply_info = {
                        'reply_id': reply.id,
                        'text': reply.text,
                        'author': reply.user.name,
                        'author_handle': reply.user.screen_name,
                        'created_at': reply.created_at,
                        'likes': reply.favorite_count,
                        'original_tweet_id': tweet_id,
                    }
                    replies_data.append(reply_info)
                    collected += 1
            
            return replies_data
            
        except Exception as e:
            print(f"   ⚠️  Could not fetch replies for tweet {tweet_id}: {e}")
            return replies_data
    
    async def collect_besharam_rang_data(self):
        """
        Main collection function for 'Besharam Rang' data.
        Searches multiple query variations and collects replies.
        """
        print("\n" + "="*60)
        print("🎬 BESHARAM RANG - Twitter/X Data Collection")
        print("="*60 + "\n")
        
        # Multiple search queries to capture different conversations
        queries = [
            'Besharam Rang',
            '#BesharamRang',
            'Besharam Rang Pathaan',
            'Besharam Rang song',
            'Besharam Rang controversy',
        ]
        
        all_tweets = []
        all_replies = []
        
        for query in queries:
            print(f"\n📌 Query: {query}")
            print("-" * 60)
            
            # Collect both Latest and Top tweets
            for search_type in ['Latest', 'Top']:
                tweets = await self.search_tweets(query, count=50, search_type=search_type)
                all_tweets.extend(tweets)
                
                # Add small delay to respect rate limits
                await asyncio.sleep(2)
            
            # Collect replies from top tweets
            print(f"\n💬 Collecting replies for '{query}' tweets...")
            for i, tweet in enumerate(tweets[:10]):  # Get replies for top 10 tweets
                tweet_id = tweet['tweet_id']
                replies = await self.get_tweet_replies(tweet_id, max_replies=20)
                all_replies.extend(replies)
                print(f"   📝 Tweet {i+1}/10: {len(replies)} replies collected")
                await asyncio.sleep(1)  # Rate limit protection
        
        # Remove duplicates based on tweet_id
        unique_tweets = {t['tweet_id']: t for t in all_tweets}.values()
        unique_replies = {r['reply_id']: r for r in all_replies}.values()
        
        self.tweets = list(unique_tweets)
        self.replies = list(unique_replies)
        
        print(f"\n✅ Collection Complete!")
        print(f"   📊 Unique Tweets: {len(self.tweets)}")
        print(f"   💬 Unique Replies: {len(self.replies)}")
    
    def save_data(self, output_dir: str = '.'):
        """Save collected data to CSV files."""
        print(f"\n💾 Saving data...")
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Save tweets
        tweets_file = os.path.join(output_dir, 'besharam_rang_tweets_2024.csv')
        df_tweets = pd.DataFrame(self.tweets)
        df_tweets.to_csv(tweets_file, index=False, encoding='utf-8-sig')
        print(f"   ✅ Tweets saved: {tweets_file}")
        
        # Save replies
        replies_file = os.path.join(output_dir, 'besharam_rang_replies_2024.csv')
        df_replies = pd.DataFrame(self.replies)
        df_replies.to_csv(replies_file, index=False, encoding='utf-8-sig')
        print(f"   ✅ Replies saved: {replies_file}")
        
        # Save combined data
        combined_file = os.path.join(output_dir, 'besharam_rang_twitter_all_2024.csv')
        
        # Add type column
        df_tweets['content_type'] = 'tweet'
        df_replies['content_type'] = 'reply'
        
        # Combine with common columns
        combined = pd.concat([
            df_tweets[['tweet_id', 'text', 'author', 'created_at', 'likes', 'content_type']].rename(columns={'tweet_id': 'id'}),
            df_replies[['reply_id', 'text', 'author', 'created_at', 'likes', 'content_type']].rename(columns={'reply_id': 'id'})
        ], ignore_index=True)
        
        combined.to_csv(combined_file, index=False, encoding='utf-8-sig')
        print(f"   ✅ Combined data saved: {combined_file}")
        
        # Save metadata
        metadata = {
            'collection_date': datetime.now().isoformat(),
            'total_tweets': len(self.tweets),
            'total_replies': len(self.replies),
            'total_items': len(self.tweets) + len(self.replies),
            'queries_used': [
                'Besharam Rang',
                '#BesharamRang',
                'Besharam Rang Pathaan',
                'Besharam Rang song',
                'Besharam Rang controversy',
            ]
        }
        
        metadata_file = os.path.join(output_dir, 'twitter_collection_metadata.json')
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        print(f"   ✅ Metadata saved: {metadata_file}")
        
        print(f"\n🎉 All data saved successfully!")
        return tweets_file, replies_file, combined_file


async def main():
    """Main execution function."""
    collector = TwitterDataCollector()
    
    try:
        # Step 1: Login
        await collector.login()
        
        # Step 2: Collect data
        await collector.collect_besharam_rang_data()
        
        # Step 3: Save data
        collector.save_data()
        
        print("\n" + "="*60)
        print("✅ Twitter/X Data Collection Complete!")
        print("="*60)
        print("\n📊 Next Steps:")
        print("   1. Run sentiment analysis on Twitter data")
        print("   2. Compare with YouTube comments")
        print("   3. Generate comparative visualizations")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Collection interrupted by user")
    except Exception as e:
        print(f"\n❌ Error occurred: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    print("🐦 Twitter/X Data Collector - VIBE Project")
    print("=" * 60)
    asyncio.run(main())
