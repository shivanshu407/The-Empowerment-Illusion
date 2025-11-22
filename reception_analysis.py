"""Reception analysis toolkit for the 'Besharam Rang' case study.

This script pulls public comments from YouTube (using OAuth 2.0) and X.com,
performs sentiment analysis with VADER, runs a simple keyword-based thematic
analysis, and prints a lightweight progress report that you can drop straight
into the presentation deck.

Setup Instructions
------------------
1. Install required libraries:
   pip install google-api-python-client google-auth-oauthlib tweepy vaderSentiment

2. Download OAuth 2.0 credentials from Google Cloud Console:
   - Go to APIs & Services → Credentials
   - Create OAuth 2.0 Client ID (Desktop app)
   - Download JSON and save as 'client_secrets.json' in this folder

3. Run the script - it will open a browser for first-time authorization:
   python reception_analysis.py

4. After first run, credentials are cached in 'token.pickle' for future use.

Security Notes
--------------
- The OAuth flow creates a 'token.pickle' file with your credentials
- Keep both 'client_secrets.json' and 'token.pickle' private
- Add them to .gitignore if using version control
"""

from __future__ import annotations

import os
import pickle
from pathlib import Path
from typing import Dict, List

import tweepy
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# YouTube API requires these specific scopes for reading comments
YOUTUBE_SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]


# ---------------------------------------------------------------------------
# OAuth 2.0 Authentication Helper
# ---------------------------------------------------------------------------

def get_authenticated_youtube_service(client_secrets_file: str = "client_secrets.json") -> build:
    """Authenticate with OAuth 2.0 and return an authenticated YouTube service object."""
    creds = None
    token_file = Path("token.pickle")
    
    # Load existing credentials from file if available
    if token_file.exists():
        with open(token_file, "rb") as token:
            creds = pickle.load(token)
    
    # If credentials don't exist or are invalid, get new ones
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Refreshing expired credentials...")
            creds.refresh(Request())
        else:
            if not Path(client_secrets_file).exists():
                print(f"ERROR: OAuth credentials file '{client_secrets_file}' not found!")
                print(f"Please download it from Google Cloud Console and place it in: {Path.cwd()}")
                return None
            
            print("\n" + "="*70)
            print("FIRST-TIME OAUTH SETUP")
            print("="*70)
            print("A browser window will open for you to authorize this app.")
            print("1. Sign in with your Google account")
            print("2. Click 'Allow' to grant access to YouTube Data")
            print("3. The credentials will be saved locally for future runs")
            print("="*70 + "\n")
            
            flow = InstalledAppFlow.from_client_secrets_file(client_secrets_file, YOUTUBE_SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save credentials for future runs
        with open(token_file, "wb") as token:
            pickle.dump(creds, token)
        print("✓ Credentials saved successfully!\n")
    
    return build("youtube", "v3", credentials=creds)


# ---------------------------------------------------------------------------
# Data collection helpers
# ---------------------------------------------------------------------------

def get_youtube_comments(video_id: str, max_results: int = 200, client_secrets_file: str = "client_secrets.json") -> List[str]:
    """Fetch `max_results` plain-text comments from the specified YouTube video using OAuth 2.0."""
    comments: List[str] = []
    
    try:
        youtube = get_authenticated_youtube_service(client_secrets_file)
        if not youtube:
            print("ERROR: Could not authenticate with YouTube. Returning zero comments.")
            return []
        
        print("Fetching YouTube comments...")
        request = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            textFormat="plainText",
            order="relevance",
            maxResults=min(max_results, 100),
        )

        while request and len(comments) < max_results:
            response = request.execute()
            for item in response.get("items", []):
                text = item["snippet"]["topLevelComment"]["snippet"].get("textDisplay", "").strip()
                if text:
                    comments.append(text)
                    if len(comments) >= max_results:
                        break
            request = youtube.commentThreads().list_next(request, response)

        print(f"✓ Fetched {len(comments)} YouTube comments.")
        return comments
    except HttpError as http_err:
        print(f"ERROR: YouTube API request failed ({http_err.resp.status}): {http_err}")
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: Unexpected issue while pulling YouTube comments: {exc}")
    return []
def search_x_posts(bearer_token: str, query: str, max_results: int = 200) -> List[str]:
	"""Collect up to `max_results` recent public posts from X.com for the query."""
	if not bearer_token:
		print("ERROR: Missing X.com bearer token. Returning zero posts.")
		return []

	posts: List[str] = []
	try:
		client = tweepy.Client(bearer_token=bearer_token, wait_on_rate_limit=True)
		paginator = tweepy.Paginator(
			client.search_recent_tweets,
			query=f"{query} -is:retweet",
			tweet_fields=["lang"],
			max_results=min(max_results, 100),
		)

		for page in paginator:
			if not page.data:
				continue
			for tweet in page.data:
				text = tweet.text.strip()
				if text:
					posts.append(text)
					if len(posts) >= max_results:
						break
			if len(posts) >= max_results:
				break

		print(f"Fetched {len(posts)} posts from X.com.")
		return posts
	except tweepy.TweepyException as exc:
		print(f"ERROR: X.com API request failed: {exc}")
	except Exception as exc:  # noqa: BLE001
		print(f"ERROR: Unexpected issue while pulling X.com posts: {exc}")
	return []


# ---------------------------------------------------------------------------
# Analysis helpers
# ---------------------------------------------------------------------------

def analyze_sentiment(texts: List[str]) -> Dict[str, int]:
	"""Classify texts as positive, negative, or neutral using VADER."""
	analyzer = SentimentIntensityAnalyzer()
	tally = {"positive": 0, "negative": 0, "neutral": 0}

	for text in texts:
		score = analyzer.polarity_scores(text)["compound"]
		if score >= 0.05:
			tally["positive"] += 1
		elif score <= -0.05:
			tally["negative"] += 1
		else:
			tally["neutral"] += 1

	return tally


def analyze_themes(texts: List[str]) -> Dict[str, int]:
	"""Tag each text with the first matching thematic bucket."""
	themes: Dict[str, Dict[str, List[str] | int]] = {
		"empowerment": {
			"count": 0,
			"keywords": ["confident", "empowering", "bold", "owning it", "fierce", "unapologetic", "stunning"],
		},
		"objectification": {
			"count": 0,
			"keywords": ["vulgar", "obscene", "cheap", "objectification", "skin show", "disappointing", "cringe"],
		},
		"controversy": {
			"count": 0,
			"keywords": ["boycott", "saffron", "bhagwa", "insult", "culture", "religion"],
		},
	}

	for text in texts:
		lowered = text.lower()
		for theme, payload in themes.items():
			if any(keyword in lowered for keyword in payload["keywords"]):
				payload["count"] += 1
				break

	return {theme: payload["count"] for theme, payload in themes.items()}


def print_report(total: int, sentiments: Dict[str, int], themes: Dict[str, int]) -> None:
	"""Pretty-print the analysis so it is presentation-ready."""
	print("\n\n--- LIVE RECEPTION ANALYSIS REPORT ---")
	print("======================================")
	print(f"Analyzed a total of {total} comments and posts.")

	print("\n1. Sentiment Analysis:")
	print("----------------------")
	if total:
		for label in ("positive", "neutral", "negative"):
			count = sentiments.get(label, 0)
			pct = (count / total) * 100 if total else 0
			print(f"- {label.capitalize():<9}: {count:>3} ({pct:5.1f}%)")
	else:
		print("No data collected.")

	print("\n2. Thematic Signals (keyword buckets):")
	print("--------------------------------------")
	if total:
		for theme, count in themes.items():
			pct = (count / total) * 100 if total else 0
			print(f"- {theme.capitalize():<14}: {count:>3} ({pct:5.1f}%)")
	else:
		print("No data collected.")

	print("\n======================================\n")


# ---------------------------------------------------------------------------
# Orchestration
# ---------------------------------------------------------------------------

def main() -> None:
    # X.com still uses bearer token
    x_bearer_token = os.getenv(
        "X_BEARER_TOKEN",
        "AAAAAAAAAAAAAAAAAAAAAKBq4gEAAAAAUFjo%2Bl58YvMV0%2F5M3yMZKSXRmEc%3D4SMoxfa4VLFD646InTK3qDwfUBThp8Y72RZn35k4JBTCyO2JtI",
    )

    # YouTube now uses OAuth 2.0 - no API key needed
    youtube_comments = get_youtube_comments("huxhqphtDrM", max_results=200)
    x_posts = search_x_posts(x_bearer_token, '"Besharam Rang" Deepika', max_results=200)

    combined = youtube_comments + x_posts
    sentiments = analyze_sentiment(combined)
    themes = analyze_themes(combined)
    print_report(len(combined), sentiments, themes)
if __name__ == "__main__":
	main()
