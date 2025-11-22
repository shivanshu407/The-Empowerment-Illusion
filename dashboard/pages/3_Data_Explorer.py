import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Data Explorer", page_icon="💾", layout="wide")

st.title("💾 Data Explorer")

# Helper to load data safely
@st.cache_data
def load_dataset(path):
    try:
        return pd.read_csv(path)
    except Exception as e:
        st.error(f"Error loading {path}: {e}")
        return pd.DataFrame()

# Dataset Dictionary
datasets = {
    "VIBE 3.0: Film Empowerment Scores": "data/empowerment_scores.csv",
    "VIBE 3.0: Film Visual Metrics": "data/film_analysis_metrics.csv",
    "VIBE 2.0: Item Songs Scored": "data/item_songs_scored.csv",
    "VIBE 2.0: Item Song Comments (NLP)": "data/item_song_comment_analysis.csv",
    "Besharam Rang Comments": "data/besharam_rang_comments_analysis.csv",
    "Choli Ke Peeche Comments": "data/choli_comments_analysis_1759987537_analyzed.csv"
}

# Sidebar Selection
selected_dataset_name = st.sidebar.selectbox("Select Dataset", list(datasets.keys()))
selected_dataset_path = datasets[selected_dataset_name]

# Load Data
df = load_dataset(selected_dataset_path)

if not df.empty:
    st.header(f"Dataset: {selected_dataset_name}")
    st.markdown(f"**Path:** `{selected_dataset_path}`")
    
    # Sidebar Filters
    st.sidebar.markdown("---")
    st.sidebar.header("Filters")
    
    # Dynamic Filters based on columns
    filtered_df = df.copy()
    
    # Text Search
    search_term = st.sidebar.text_input("Global Text Search")
    if search_term:
        mask = filtered_df.astype(str).apply(lambda x: x.str.contains(search_term, case=False, na=False)).any(axis=1)
        filtered_df = filtered_df[mask]
    
    # Column Filters
    categorical_cols = filtered_df.select_dtypes(include=['object']).columns
    numeric_cols = filtered_df.select_dtypes(include=['number']).columns
    
    # Filter by Category (if exists)
    if 'Category' in filtered_df.columns:
        categories = filtered_df['Category'].unique().tolist()
        selected_cats = st.sidebar.multiselect("Filter by Category", categories, default=categories)
        filtered_df = filtered_df[filtered_df['Category'].isin(selected_cats)]
        
    # Filter by Song Title (if exists)
    if 'Song_Title' in filtered_df.columns:
        songs = filtered_df['Song_Title'].unique().tolist()
        if len(songs) > 10:
            selected_song = st.sidebar.selectbox("Filter by Song", ["All"] + sorted(songs))
            if selected_song != "All":
                filtered_df = filtered_df[filtered_df['Song_Title'] == selected_song]
    
    # Display Stats
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Rows", len(filtered_df))
    with col2:
        st.metric("Total Columns", len(filtered_df.columns))
        
    # Display Data
    st.dataframe(filtered_df, use_container_width=True)
    
    # Download Button
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        "Download Filtered CSV",
        csv,
        f"{selected_dataset_name.replace(' ', '_').lower()}.csv",
        "text/csv",
        key='download-csv'
    )
    
    # Column Info
    with st.expander("Column Information"):
        st.write(filtered_df.dtypes)

else:
    st.warning(f"Dataset not found or empty: {selected_dataset_path}")
