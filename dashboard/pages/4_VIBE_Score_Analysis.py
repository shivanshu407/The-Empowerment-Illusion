import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

st.set_page_config(page_title="VIBE Score Analysis", page_icon="📊", layout="wide")

# Load data
# Load data
@st.cache_data
def load_vibe_scores():
    try:
        df = pd.read_csv('data/item_songs_scored.csv')
        # Standardize columns to match expected format
        df = df.rename(columns={
            'Song_Title': 'Song',
            'Comment_Score': 'Narrative_Bias_Score' # Mapping Comment Score to Narrative Bias for compatibility
        })
        return df
    except:
        return None

# Header
st.title("🎯 VIBE Score Analysis")
st.markdown("**Visual Impact & Bias Evaluation - Industry Leaderboard**")
st.divider()

# Load scores
scores_df = load_vibe_scores()

if scores_df is None or scores_df.empty:
    st.warning("VIBE scores not yet calculated. Run `python scripts/process_item_songs.py` first.")
    st.stop()

# Key Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Songs Analyzed",
        len(scores_df),
        help="Number of songs with complete AI analysis"
    )

with col2:
    avg_score = scores_df['VIBE_Score'].mean()
    st.metric(
        "Industry Average",
        f"{avg_score:.1f}/100",
        help="Average VIBE Score (>50 = significant objectification)"
    )

with col3:
    # Top song is now based on VIBE Score (Higher is better/less objectified in VIBE 2.0 logic?)
    # Wait, in VIBE 2.0 (process_item_songs.py), Higher VIBE Score = Less Objectification.
    # But in the old script (calculate_vibe_score.py), it seemed Higher = Worse?
    # Let's check the dashboard logic.
    # In 6_VIBE2...: "Higher = Less Objectified" (Green)
    # In 4_VIBE...: "Highest Score" was shown.
    
    # Let's show "Best VIBE Score" (Highest)
    top_song = scores_df.nlargest(1, 'VIBE_Score').iloc[0]
    st.metric(
        "Highest VIBE Score",
        f"{top_song['VIBE_Score']:.1f}",
        delta=top_song['Song'],
        delta_color="normal"
    )

with col4:
    avg_bf_ratio = scores_df['Body_Face_Ratio'].mean()
    st.metric(
        "Avg Body-Face Ratio",
        f"{avg_bf_ratio:.1f}x",
        help="Camera focuses on body X times more than face"
    )

st.divider()

# Main Content
tab1, tab2, tab3 = st.tabs(["📊 Leaderboard", "📈 Visual Metrics", "🔍 Deep Dive"])

with tab1:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🚨 Most Objectifying Songs (Lowest VIBE Score)")
        # Lowest VIBE Score = Most Objectified
        bottom_5 = scores_df.nsmallest(5, 'VIBE_Score')
        
        for idx, row in bottom_5.iterrows():
            st.markdown(f"**{row['Song']}**")
            st.progress(int(row['VIBE_Score']))
            st.caption(f"Score: {row['VIBE_Score']:.1f} | Body/Face: {row['Body_Face_Ratio']:.1f}x")
            st.divider()
            
    with col2:
        st.subheader("✅ Least Objectifying Songs (Highest VIBE Score)")
        # Highest VIBE Score = Least Objectified
        top_5 = scores_df.nlargest(5, 'VIBE_Score')
        
        for idx, row in top_5.iterrows():
            st.markdown(f"**{row['Song']}**")
            st.progress(int(row['VIBE_Score']))
            st.caption(f"Score: {row['VIBE_Score']:.1f} | Body/Face: {row['Body_Face_Ratio']:.1f}x")
            st.divider()

with tab2:
    st.subheader("Visual Bias Metrics Distribution")
    
    # Bar chart: VIBE Scores
    fig1 = px.bar(
        scores_df.nlargest(10, 'VIBE_Score'),
        x='Song',
        y='VIBE_Score',
        color='VIBE_Score',
        color_continuous_scale='Greens', # Green for high score (good)
        title="Top 10 VIBE Scores (Least Objectified)",
        labels={'VIBE_Score': 'Score (0-100)'}
    )
    fig1.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig1, use_container_width=True)
    
    # Scatter: Body-Face Ratio vs Skin Exposure
    fig2 = px.scatter(
        scores_df,
        x='Body_Face_Ratio',
        y='Skin_Exposure_Pct',
        size='VIBE_Score',
        color='VIBE_Score',
        hover_data=['Song'],
        color_continuous_scale='RdYlGn', # Red low, Green high
        title="Body-Focus vs Skin Exposure",
        labels={
            'Body_Face_Ratio': 'Body-to-Face Ratio',
            'Skin_Exposure_Pct': 'Skin Exposure (%)'
        }
    )
    st.plotly_chart(fig2, use_container_width=True)
    
    # Distribution histogram
    col1, col2 = st.columns(2)
    
    with col1:
        fig3 = px.histogram(
            scores_df,
            x='Body_Face_Ratio',
            nbins=10,
            title="Body-Face Ratio Distribution"
        )
        st.plotly_chart(fig3, use_container_width=True)
    
    with col2:
        fig4 = px.histogram(
            scores_df,
            x='Skin_Exposure_Pct',
            nbins=10,
            title="Skin Exposure Distribution"
        )
        st.plotly_chart(fig4, use_container_width=True)

with tab3:
    st.subheader("Song Details")
    
    selected_song = st.selectbox(
        "Select a song to analyze:",
        scores_df['Song'].sort_values().tolist()
    )
    
    song_data = scores_df[scores_df['Song'] == selected_song].iloc[0]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"### {selected_song}")
        st.metric("VIBE Score", f"{song_data['VIBE_Score']:.1f}/100")
        
        # Gauge chart for VIBE score
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=song_data['VIBE_Score'],
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Empowerment Level"},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "lightgreen"}, # Green bar
                'steps': [
                    {'range': [0, 40], 'color': "red"},
                    {'range': [40, 70], 'color': "yellow"},
                    {'range': [70, 100], 'color': "green"}
                ],
                'threshold': {
                    'line': {'color': "black", 'width': 4},
                    'thickness': 0.75,
                    'value': song_data['VIBE_Score']
                }
            }
        ))
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Breakdown")
        
        # Metrics
        st.metric("Body-to-Face Ratio", f"{song_data['Body_Face_Ratio']:.2f}x")
        st.caption("Camera focuses on body vs face")
        
        st.metric("Skin Exposure", f"{song_data['Skin_Exposure_Pct']:.1f}%")
        st.caption("Average percentage of skin pixels on screen")
        
        st.metric("Comment Score", f"{song_data['Narrative_Bias_Score']:.1f}")
        st.caption("Audience sentiment (Higher = More Appreciative)")
        
        # Interpretation
        st.markdown("---")
        st.markdown("#### Interpretation")
        
        if song_data['VIBE_Score'] >= 80:
            st.success("✅ **LOW objectification** - Balanced representation")
        elif song_data['VIBE_Score'] >= 50:
            st.warning("⚠️ **MODERATE objectification** - Some male gaze elements")
        else:
            st.error("🚨 **HIGH objectification** - Significant sexualization")

# Footer
st.divider()
st.caption("Analysis powered by VIBE AI Engine (MediaPipe, OpenCV, NLP)")
