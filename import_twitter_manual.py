"""
Twitter Data Import Tool - VIBE Project
=======================================
Helper tool to import manually collected Twitter data.

Since automated scraping is blocked, this tool helps you:
1. Export data from Twitter Advanced Search manually
2. Import and format it for analysis

Usage:
    python import_twitter_manual.py
"""

import pandas as pd
import json
from datetime import datetime
import os


def create_sample_template():
    """Create a sample CSV template for manual data entry."""
    print("📝 Creating sample template...")
    
    sample_data = {
        'tweet_id': ['1234567890', '1234567891', '1234567892'],
        'date': ['2022-12-15 10:30:00', '2022-12-16 14:20:00', '2023-01-10 09:15:00'],
        'text': [
            'Besharam Rang song is amazing! #BesharamRang',
            'Loved the choreography in Besharam Rang',
            'Deepika looks stunning in Besharam Rang'
        ],
        'username': ['user1', 'user2', 'user3'],
        'display_name': ['User One', 'User Two', 'User Three'],
        'followers': [1000, 2500, 500],
        'retweet_count': [10, 25, 5],
        'like_count': [100, 250, 50],
        'reply_count': [5, 12, 3],
        'language': ['en', 'en', 'en'],
    }
    
    df = pd.DataFrame(sample_data)
    template_file = 'twitter_data_template.csv'
    df.to_csv(template_file, index=False, encoding='utf-8-sig')
    
    print(f"✅ Template created: {template_file}")
    print("\n📋 Instructions:")
    print("   1. Open this template in Excel/Google Sheets")
    print("   2. Add your manually collected Twitter data")
    print("   3. Save as 'besharam_rang_twitter_manual.csv'")
    print("   4. Run this script again to process the data")


def import_manual_data(input_file: str = 'besharam_rang_twitter_manual.csv'):
    """Import and process manually collected Twitter data."""
    
    if not os.path.exists(input_file):
        print(f"❌ File not found: {input_file}")
        print("\n💡 Options:")
        print("   1. Create the template file first")
        print("   2. Make sure your data file is named correctly")
        return False
    
    print(f"📂 Loading data from: {input_file}")
    
    try:
        # Load the data
        df = pd.read_csv(input_file, encoding='utf-8-sig')
        
        print(f"✅ Loaded {len(df)} tweets")
        
        # Validate required columns
        required_cols = ['text', 'date']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            print(f"⚠️  Missing required columns: {missing_cols}")
            print("   Minimum required: 'text' and 'date'")
            return False
        
        # Add missing columns with defaults
        if 'tweet_id' not in df.columns:
            df['tweet_id'] = range(1, len(df) + 1)
        if 'username' not in df.columns:
            df['username'] = 'unknown'
        if 'like_count' not in df.columns:
            df['like_count'] = 0
        if 'retweet_count' not in df.columns:
            df['retweet_count'] = 0
        if 'reply_count' not in df.columns:
            df['reply_count'] = 0
        
        # Save processed data
        output_file = 'besharam_rang_twitter_processed.csv'
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"✅ Processed data saved: {output_file}")
        
        # Create metadata
        metadata = {
            'import_date': datetime.now().isoformat(),
            'source': 'manual_collection',
            'total_tweets': len(df),
            'columns': list(df.columns)
        }
        
        metadata_file = 'twitter_manual_metadata.json'
        with open(metadata_file, 'w') as f:
            json.dump(metadata, f, indent=2)
        print(f"✅ Metadata saved: {metadata_file}")
        
        print("\n📊 Data Summary:")
        print(f"   Total tweets: {len(df)}")
        if 'like_count' in df.columns:
            print(f"   Total likes: {df['like_count'].sum():,}")
        if 'retweet_count' in df.columns:
            print(f"   Total retweets: {df['retweet_count'].sum():,}")
        
        print("\n✅ Ready for sentiment analysis!")
        print(f"   Use filename: {output_file}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error processing data: {e}")
        import traceback
        traceback.print_exc()
        return False


def show_manual_collection_guide():
    """Display guide for manual Twitter data collection."""
    print("\n" + "="*70)
    print("📖 MANUAL TWITTER DATA COLLECTION GUIDE")
    print("="*70)
    
    guide = """
Since automated scraping is blocked by Twitter/Cloudflare, here's how to
collect Twitter data manually for your VIBE project:

METHOD 1: Twitter Advanced Search (Recommended)
-----------------------------------------------
1. Go to: https://twitter.com/search-advanced
2. Fill in:
   - Words: "Besharam Rang" OR #BesharamRang
   - Dates: From 2022-12-01 to present
   - Language: Any (or specify English/Hindi)
3. Click Search
4. Copy tweets manually or use browser extensions:
   - Twitter Media Downloader
   - Social Media Scraper extensions

METHOD 2: Twitter Export Feature
---------------------------------
1. Go to your Twitter account
2. Request your Twitter archive (Settings > Your account > Download archive)
3. Search for Besharam Rang related content
4. Export relevant tweets

METHOD 3: Copy-Paste Method (Quick)
------------------------------------
1. Search "Besharam Rang" on Twitter
2. Open developer tools (F12)
3. Copy tweets text, dates, likes, retweets
4. Paste into the template CSV

DATA TO COLLECT (Minimum):
--------------------------
- Tweet text (required)
- Date posted (required)
- Username (optional but helpful)
- Like count (optional)
- Retweet count (optional)
- Reply count (optional)

HOW MUCH DATA?
--------------
For your comparative analysis:
- Minimum: 50-100 tweets (quick analysis)
- Recommended: 200-500 tweets (good comparison)
- Ideal: 500+ tweets (comprehensive analysis)

ALTERNATIVE: Use Existing Dataset
----------------------------------
If manual collection is too time-consuming, consider:
1. Using only YouTube comments (still valid research)
2. Focus on comparative analysis between 2022 vs 1993 YouTube only
3. Cite limitations in your methodology

Next Steps:
-----------
1. Run: python import_twitter_manual.py --template
   (Creates template file)
2. Fill in your manually collected data
3. Run: python import_twitter_manual.py --import
   (Processes your data)
4. Run: python analyze_twitter_sentiment.py
   (Analyzes sentiment)
"""
    
    print(guide)
    print("="*70)


def main():
    """Main execution."""
    import sys
    
    print("🐦 Twitter Manual Data Import Tool - VIBE Project")
    print("="*60)
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--template':
            create_sample_template()
        elif sys.argv[1] == '--import':
            import_manual_data()
        elif sys.argv[1] == '--guide':
            show_manual_collection_guide()
        else:
            print("Usage:")
            print("  python import_twitter_manual.py --template  (Create template)")
            print("  python import_twitter_manual.py --import    (Import your data)")
            print("  python import_twitter_manual.py --guide     (Show collection guide)")
    else:
        # Interactive mode
        print("\nWhat would you like to do?")
        print("1. Create data template")
        print("2. Import collected data")
        print("3. Show collection guide")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            create_sample_template()
        elif choice == '2':
            import_manual_data()
        elif choice == '3':
            show_manual_collection_guide()
        elif choice == '4':
            print("Goodbye!")
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
