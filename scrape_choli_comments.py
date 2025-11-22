"""
scrape_choli_comments.py
Scrape YouTube comments for "Choli Ke Peeche" (1993) video analysis
URL: https://www.youtube.com/watch?v=3OXiqmUhB70
"""

import json
import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import random

# Video URL for Choli Ke Peeche (1993)
VIDEO_URL = "https://www.youtube.com/watch?v=3OXiqmUhB70"

def setup_driver():
    """Setup Chrome driver with options"""
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

def scroll_and_collect_comments(driver, max_comments=5000):
    """Scroll down and collect comments"""
    print(f"Starting to collect comments for: {VIDEO_URL}")
    
    # Navigate to video
    driver.get(VIDEO_URL)
    time.sleep(5)
    
    # Wait for comments section to load
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "ytd-comments"))
        )
        print("✓ Comments section loaded")
    except:
        print("✗ Comments section not found, continuing anyway...")
    
    # Scroll to comments section
    driver.execute_script("window.scrollTo(0, 1000);")
    time.sleep(3)
    
    comments_data = []
    last_comment_count = 0
    no_new_comments_count = 0
    
    print("Starting comment collection...")
    
    while len(comments_data) < max_comments:
        # Scroll down
        driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
        time.sleep(random.uniform(2, 4))  # Random delay to avoid detection
        
        # Find all comment elements
        comment_elements = driver.find_elements(By.CSS_SELECTOR, "ytd-comment-thread-renderer")
        
        current_comments = []
        for element in comment_elements[len(comments_data):]:
            try:
                # Extract comment data
                author_elem = element.find_element(By.CSS_SELECTOR, "a#author-text span")
                author = author_elem.text.strip()
                
                comment_elem = element.find_element(By.CSS_SELECTOR, "yt-formatted-string#content-text")
                comment_text = comment_elem.text.strip()
                
                # Try to get like count
                try:
                    like_elem = element.find_element(By.CSS_SELECTOR, "span#vote-count-middle")
                    likes = like_elem.text.strip()
                    likes = int(likes) if likes.isdigit() else 0
                except:
                    likes = 0
                
                # Try to get timestamp
                try:
                    time_elem = element.find_element(By.CSS_SELECTOR, "a.yt-simple-endpoint span")
                    timestamp = time_elem.text.strip()
                except:
                    timestamp = "Unknown"
                
                if comment_text and author:
                    comment_data = {
                        'comment': comment_text,
                        'author': author,
                        'likes': likes,
                        'timestamp': timestamp
                    }
                    current_comments.append(comment_data)
                    
            except Exception as e:
                continue
        
        # Add new comments
        for comment in current_comments:
            if comment not in comments_data:
                comments_data.append(comment)
        
        # Check progress
        current_count = len(comments_data)
        print(f"Collected {current_count} comments...")
        
        # Check if we're getting new comments
        if current_count == last_comment_count:
            no_new_comments_count += 1
            if no_new_comments_count >= 5:  # If no new comments for 5 scrolls, break
                print("No new comments found, ending collection")
                break
        else:
            no_new_comments_count = 0
            last_comment_count = current_count
        
        # Break if we've reached our target
        if current_count >= max_comments:
            break
    
    return comments_data

def save_comments(comments_data, filename_prefix="choli_comments"):
    """Save comments to JSON and CSV files"""
    timestamp = int(time.time())
    
    # Save as JSON
    json_filename = f"{filename_prefix}_{timestamp}.jsonl"
    with open(json_filename, 'w', encoding='utf-8') as f:
        for comment in comments_data:
            f.write(json.dumps(comment, ensure_ascii=False) + '\n')
    
    # Save as CSV
    csv_filename = f"{filename_prefix}_{timestamp}.csv"
    with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
        if comments_data:
            writer = csv.DictWriter(f, fieldnames=['comment', 'author', 'likes', 'timestamp'])
            writer.writeheader()
            writer.writerows(comments_data)
    
    print(f"✓ Saved {len(comments_data)} comments to:")
    print(f"  - {json_filename}")
    print(f"  - {csv_filename}")
    
    return json_filename, csv_filename

def main():
    """Main function to scrape Choli Ke Peeche comments"""
    print("="*60)
    print("CHOLI KE PEECHE - COMMENT SCRAPING")
    print("="*60)
    print(f"Target URL: {VIDEO_URL}")
    print("Setting up browser...")
    
    driver = None
    try:
        driver = setup_driver()
        print("✓ Browser setup complete")
        
        # Collect comments
        comments = scroll_and_collect_comments(driver, max_comments=5000)
        
        if comments:
            # Save comments
            json_file, csv_file = save_comments(comments)
            
            print("\n" + "="*60)
            print("SCRAPING COMPLETE")
            print("="*60)
            print(f"Total comments collected: {len(comments)}")
            print(f"Files saved: {json_file}, {csv_file}")
            
            # Show sample comments
            print("\nSample comments:")
            for i, comment in enumerate(comments[:5]):
                print(f"{i+1}. [{comment['likes']} likes] {comment['comment'][:100]}...")
                
        else:
            print("✗ No comments collected")
            
    except Exception as e:
        print(f"✗ Error during scraping: {e}")
        
    finally:
        if driver:
            driver.quit()
            print("✓ Browser closed")

if __name__ == "__main__":
    main()