import pandas as pd
import streamlit as st
import os

# Constants
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHOLI_CSV_PATH = os.path.join(BASE_DIR, "data", "comments", "Choli_Ke_Peeche.csv")
BESHARAM_CSV_PATH = os.path.join(BASE_DIR, "besharam_rang_comments_analysis.csv")

@st.cache_data
def load_data():
    """
    Load and preprocess the Choli and Besharam Rang datasets.
    """
    # Load Choli Data
    try:
        choli_df = pd.read_csv(CHOLI_CSV_PATH)
        # Normalize column names
        choli_df.rename(columns={'sentiment': 'Sentiment', 'themes': 'Themes', 'text': 'Comment'}, inplace=True)
        choli_df['Source'] = 'Choli Ke Peeche (1993)'
        # Ensure Timestamp is datetime
        if 'Timestamp' in choli_df.columns:
             choli_df['Date'] = pd.to_datetime(choli_df['Timestamp'], unit='s')
        elif 'published' in choli_df.columns:
             choli_df['Date'] = pd.to_datetime(choli_df['published'], unit='s')
    except Exception as e:
        st.error(f"Error loading Choli data: {e}")
        choli_df = pd.DataFrame()

    # Load Besharam Data
    try:
        besharam_df = pd.read_csv(BESHARAM_CSV_PATH)
        # Normalize column names
        besharam_df.rename(columns={'sentiment': 'Sentiment', 'themes': 'Themes'}, inplace=True)
        besharam_df['Source'] = 'Besharam Rang (2022)'
        # Ensure Timestamp is datetime
        if 'Timestamp' in besharam_df.columns:
            besharam_df['Date'] = pd.to_datetime(besharam_df['Timestamp'], unit='s')
    except Exception as e:
        st.error(f"Error loading Besharam data: {e}")
        besharam_df = pd.DataFrame()

    return choli_df, besharam_df

def get_sentiment_stats(df):
    """
    Calculate sentiment statistics for a dataframe.
    """
    if df.empty:
        return {}
    
    total = len(df)
    sentiment_counts = df['Sentiment'].value_counts()
    
    stats = {
        'Total': total,
        'Positive': sentiment_counts.get('Positive', 0),
        'Neutral': sentiment_counts.get('Neutral', 0),
        'Negative': sentiment_counts.get('Negative', 0),
        'Positive_Pct': (sentiment_counts.get('Positive', 0) / total) * 100 if total > 0 else 0,
        'Negative_Pct': (sentiment_counts.get('Negative', 0) / total) * 100 if total > 0 else 0
    }
    return stats
