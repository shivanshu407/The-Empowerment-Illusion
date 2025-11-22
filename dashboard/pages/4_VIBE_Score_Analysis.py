import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

st.set_page_config(page_title="VIBE Score Analysis", page_icon="📊", layout="wide")

# Load data
@st.cache_data
def load_vibe_scores():
    try:
        df = pd.read_csv('data/vibe_scores.csv')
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
    st.warning("VIBE scores not yet calculated. Run `python scripts/calculate_vibe_score.py` first.")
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
    top_song = scores_df.iloc[0]
    st.metric(
        "Highest Score",
        f"{top_song['VIBE_Score']:.1f}",
        delta=top_song['Song'],
        delta_color="inverse"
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
    st.subheader("🚨 Most Objectifying Songs")
    
    # Top 5
    top_5 = scores_df.head(5)
    
    for idx, row in top_5.iterrows():
        col1, col2, col3 = st.columns([3, 1, 1])
        
        with col1:
            st.markdown(f"**#{idx+1}. {row['Song']}**")
        
        with col2:
            # Color-coded score badge
            if row['VIBE_Score'] >= 80:
                color = "🔴"
            elif row['VIBE_Score'] >= 60:
                color = "🟠"
            else:
                color = "🟡"
            st.markdown(f"{color} **{row['VIBE_Score']:.1f}**")
        
        with col3:
            st.progress(int(row['VIBE_Score']))
        
        # Metrics breakdown
        st.caption(f"Body/Face: {row['Body_Face_Ratio']:.1f}x | Skin: {row['Skin_Exposure_Pct']:.1f}%")
        st.divider()
    
    st.subheader("✅ Least Objectifying Songs")
    bottom_3 = scores_df.tail(3).iloc[::-1]  # Reverse to show lowest first
    
    for idx, row in bottom_3.iterrows():
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"**{row['Song']}**")
        
        with col2:
            st.markdown(f"🟢 **{row['VIBE_Score']:.1f}**")
        
        st.caption(f"Body/Face: {row['Body_Face_Ratio']:.1f}x | Skin: {row['Skin_Exposure_Pct']:.1f}%")

with tab2:
    st.subheader("Visual Bias Metrics Distribution")
    
    # Bar chart: VIBE Scores
    fig1 = px.bar(
        scores_df.head(10),
        x='Song',
        y='VIBE_Score',
        color='VIBE_Score',
        color_continuous_scale='Reds',
        title="Top 10 VIBE Scores",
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
        color_continuous_scale='Reds',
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
        scores_df['Song'].tolist()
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
            title={'text': "Objectification Level"},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkred"},
                'steps': [
                    {'range': [0, 50], 'color': "lightgreen"},
                    {'range': [50, 80], 'color': "yellow"},
                    {'range': [80, 100], 'color': "red"}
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
        
        st.metric("Narrative Bias Score", f"{song_data['Narrative_Bias_Score']:.1f}")
        st.caption("Based on objectifying language in news coverage")
        
        # Interpretation
        st.markdown("---")
        st.markdown("#### Interpretation")
        
        if song_data['VIBE_Score'] >= 80:
            st.error("🚨 **EXTREME objectification** - Hyper-sexualized with excessive body focus and skin exposure")
        elif song_data['VIBE_Score'] >= 60:
            st.warning("⚠️ **HIGH objectification** - Significant male gaze elements present")
        elif song_data['VIBE_Score'] >= 50:
            st.info("ℹ️ **MODERATE objectification** - Some objectifying elements")
        else:
            st.success("✅ **LOW objectification** - More balanced representation")

# Footer
st.divider()
st.caption("Analysis powered by VIBE AI Engine (MediaPipe, OpenCV, NLP)")
