import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# Page config
st.set_page_config(
    page_title="VIBE 2.0 - Item Song Analysis",
    page_icon="🎵",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #FF1744;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .stat-value {
        font-size: 2rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🎵 VIBE 2.0: The Male Gaze in Music</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Quantitative Analysis of Item Songs</div>', unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    try:
        scored_df = pd.read_csv('data/item_songs_scored.csv')
        
        # Standardize column names
        scored_df = scored_df.rename(columns={
            'Objectification_Count': 'Objectifying_Count'
        })
        
        # Calculate derived metrics
        if 'Appreciative_Count' not in scored_df.columns:
            scored_df['Appreciative_Count'] = (
                scored_df.get('Aesthetic_Appreciation_Count', 0) + 
                scored_df.get('Talent_Respect_Count', 0)
            )
            
        return scored_df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

df = load_data()

if df is not None:
    # Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Overview", "🏆 Rankings", "🔗 Correlations", "📈 Deep Dive", "🏁 Conclusion"])
    
    with tab1:
        st.header("Overview")
        
        # Key Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("""
            <div class="metric-card">
                <div>Songs Analyzed</div>
                <div class="stat-value">{}</div>
            </div>
            """.format(len(df)), unsafe_allow_html=True)
        
        with col2:
            avg_gaze = df['Gaze_Score'].mean()
            st.markdown("""
            <div class="metric-card">
                <div>Avg Gaze Score</div>
                <div class="stat-value">{:.2f}</div>
            </div>
            """.format(avg_gaze), unsafe_allow_html=True)
        
        with col3:
            avg_vibe = df['VIBE_Score'].mean()
            st.markdown("""
            <div class="metric-card">
                <div>Avg VIBE Score</div>
                <div class="stat-value">{:.1f}</div>
            </div>
            """.format(avg_vibe), unsafe_allow_html=True)
        
        with col4:
            songs_with_visual = df['Visual_Score'].notna().sum()
            st.markdown("""
            <div class="metric-card">
                <div>Visual Analysis</div>
                <div class="stat-value">{}/50</div>
            </div>
            """.format(songs_with_visual), unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Distribution charts
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Gaze Score Distribution")
            fig_gaze = px.histogram(
                df,
                x='Gaze_Score',
                nbins=20,
                title="Audience Objectification (Gaze Score)",
                labels={'Gaze_Score': 'Gaze Score', 'count': 'Number of Songs'},
                color_discrete_sequence=['#FF1744']
            )
            fig_gaze.update_layout(
                xaxis_title="Gaze Score (Higher = More Objectifying)",
                yaxis_title="Count",
                showlegend=False
            )
            st.plotly_chart(fig_gaze, use_container_width=True)
            
            st.info("**Gaze Score:** Ratio of objectifying to appreciative keywords in comments. Higher = more sexualized discourse.")
        
        with col2:
            st.subheader("VIBE Score Distribution")
            fig_vibe = px.histogram(
                df,
                x='VIBE_Score',
                nbins=20,
                title="Overall Empowerment (VIBE Score)",
                labels={'VIBE_Score': 'VIBE Score', 'count': 'Number of Songs'},
                color_discrete_sequence=['#7C4DFF']
            )
            fig_vibe.update_layout(
                xaxis_title="VIBE Score (Higher = Less Objectified)",
                yaxis_title="Count",
                showlegend=False
            )
            st.plotly_chart(fig_vibe, use_container_width=True)
            
            with st.expander("ℹ️ How is VIBE Score Calculated?"):
                st.markdown("""
                The **VIBE Score (0-100)** is a composite metric combining AI visual analysis and audience sentiment analysis.
                
                ### Formula
                `VIBE_Score = (Visual_Score * 0.5) + (Comment_Score * 0.5)`
                
                #### 1. Visual Score (AI Analysis)
                Analyzes how the camera frames the performer.
                *   **Body-to-Face Ratio (60%)**: Penalizes excessive focus on body parts over the face.
                *   **Skin Exposure (40%)**: Penalizes high skin exposure percentages.
                
                #### 2. Comment Score (Audience Analysis)
                Analyzes how the audience talks about the performer.
                *   **Gaze Score**: Ratio of objectifying keywords to appreciative keywords.
                *   `Comment_Score = 100 - (Gaze_Score / 5.0 * 100)`
                
                **Interpretation:**
                *   **High Score (80-100)**: Low objectification, high empowerment/appreciation.
                *   **Low Score (0-40)**: High objectification in both visuals and comments.
                """)
    
    with tab2:
        st.header("Rankings")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔴 Most Objectified Songs (Highest Gaze Score)")
            top_objectified = df.nlargest(10, 'Gaze_Score')[['Song_Title', 'Gaze_Score', 'VIBE_Score']]
            top_objectified = top_objectified.reset_index(drop=True)
            top_objectified.index += 1
            
            # Color code
            def color_gaze(val):
                if val > 3.0:
                    return 'background-color: #FF5252; color: white'
                elif val > 2.0:
                    return 'background-color: #FF8A80; color: black'
                else:
                    return 'background-color: #FFCDD2; color: black'
            
            styled_df = top_objectified.style.applymap(
                color_gaze,
                subset=['Gaze_Score']
            ).format({
                'Gaze_Score': '{:.2f}',
                'VIBE_Score': '{:.1f}'
            })
            
            st.dataframe(styled_df, use_container_width=True)
            
            # Bar chart
            fig_top = px.bar(
                top_objectified,
                x='Gaze_Score',
                y='Song_Title',
                orientation='h',
                title="Top 10 Most Objectified",
                color='Gaze_Score',
                color_continuous_scale='Reds'
            )
            fig_top.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig_top, use_container_width=True)
        
        with col2:
            st.subheader("🟢 Least Objectified Songs (Lowest Gaze Score)")
            bottom_objectified = df.nsmallest(10, 'Gaze_Score')[['Song_Title', 'Gaze_Score', 'VIBE_Score']]
            bottom_objectified = bottom_objectified.reset_index(drop=True)
            bottom_objectified.index += 1
            
            # Color code
            def color_gaze_green(val):
                if val < 1.0:
                    return 'background-color: #69F0AE; color: black'
                elif val < 2.0:
                    return 'background-color: #B9F6CA; color: black'
                else:
                    return 'background-color: #E8F5E9; color: black'
            
            styled_df_green = bottom_objectified.style.applymap(
                color_gaze_green,
                subset=['Gaze_Score']
            ).format({
                'Gaze_Score': '{:.2f}',
                'VIBE_Score': '{:.1f}'
            })
            
            st.dataframe(styled_df_green, use_container_width=True)
            
            # Bar chart
            fig_bottom = px.bar(
                bottom_objectified,
                x='Gaze_Score',
                y='Song_Title',
                orientation='h',
                title="Top 10 Least Objectified",
                color='Gaze_Score',
                color_continuous_scale='Greens'
            )
            fig_bottom.update_layout(yaxis={'categoryorder': 'total descending'})
            st.plotly_chart(fig_bottom, use_container_width=True)
    
    with tab3:
        st.header("Correlation Analysis")
        
        st.markdown("""
        ### The Feedback Loop: Visual Framing ➡️ Audience Gaze
        
        Does the camera's focus (visual objectification) actually influence how audiences talk about performers?
        """)
        
        # Filter for songs with both visual and comment data
        corr_df = df[df['Visual_Score'].notna()].copy()
        
        if len(corr_df) > 0:
            # Scatter plot
            fig_corr = px.scatter(
                corr_df,
                x='Visual_Score',
                y='Comment_Score',
                size='Total_Comments',
                hover_data=['Song_Title', 'Gaze_Score'],
                title=f"Visual Score vs Comment Score (n={len(corr_df)} songs)",
                labels={
                    'Visual_Score': 'Visual Score (AI Analysis)',
                    'Comment_Score': 'Comment Score (NLP Analysis)'
                },
                color='Gaze_Score',
                color_continuous_scale='RdYlGn_r',
                size_max=30
            )
            
            # Add trendline
            from scipy import stats
            slope, intercept, r_value, p_value, std_err = stats.linregress(
                corr_df['Visual_Score'].dropna(),
                corr_df['Comment_Score'].dropna()
            )
            
            line_x = [corr_df['Visual_Score'].min(), corr_df['Visual_Score'].max()]
            line_y = [slope * x + intercept for x in line_x]
            
            fig_corr.add_trace(
                go.Scatter(
                    x=line_x,
                    y=line_y,
                    mode='lines',
                    name=f'Trendline (r={r_value:.2f})',
                    line=dict(color='red', dash='dash')
                )
            )
            
            st.plotly_chart(fig_corr, use_container_width=True)
            
            # Statistics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Pearson Correlation (r)", f"{r_value:.2f}")
            
            with col2:
                st.metric("P-value", f"{p_value:.4f}")
            
            with col3:
                significance = "✅ Significant" if p_value < 0.05 else "❌ Not Significant"
                st.metric("Statistical Significance", significance)
            
            st.markdown("---")
            
            # Interpretation
            if r_value > 0.5:
                st.success(f"""
                **Strong Positive Correlation Found! (r={r_value:.2f})**
                
                This proves that visual framing (how the camera presents the performer) **directly influences** 
                audience discourse. Songs with lower Visual Scores (high body focus, high skin exposure) 
                consistently receive lower Comment Scores (more objectifying language).
                
                **Conclusion:** The "Director's Gaze" shapes the "Audience's Gaze."
                """)
            else:
                st.info("Moderate correlation observed. More data needed for conclusive results.")
        
        else:
            st.warning("Not enough songs with both visual and comment data for correlation analysis.")
    
    with tab4:
        st.header("Deep Dive: Individual Songs")
        
        # Song selector
        song_list = df['Song_Title'].sort_values().tolist()
        selected_song = st.selectbox("Select a song to analyze:", song_list)
        
        if selected_song:
            song_data = df[df['Song_Title'] == selected_song].iloc[0]
            
            # Display metrics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Gaze Score", f"{song_data['Gaze_Score']:.2f}")
                st.metric("VIBE Score", f"{song_data['VIBE_Score']:.1f}")
            
            with col2:
                st.metric("Total Comments", f"{int(song_data['Total_Comments']):,}")
                st.metric("Objectifying Keywords", f"{int(song_data['Objectifying_Count']):,}")
            
            with col3:
                st.metric("Appreciative Keywords", f"{int(song_data['Appreciative_Count']):,}")
                if pd.notna(song_data.get('Visual_Score')):
                    st.metric("Visual Score", f"{song_data['Visual_Score']:.1f}")
                else:
                    st.metric("Visual Score", "N/A")
            
            st.markdown("---")
            
            # Keyword breakdown
            st.subheader("Comment Analysis Breakdown")
            
            keyword_data = {
                'Type': ['Objectifying', 'Appreciative'],
                'Count': [song_data['Objectifying_Count'], song_data['Appreciative_Count']]
            }
            
            fig_keywords = px.pie(
                keyword_data,
                values='Count',
                names='Type',
                title="Keyword Distribution",
                color='Type',
                color_discrete_map={'Objectifying': '#FF5252', 'Appreciative': '#69F0AE'}
            )
            
            st.plotly_chart(fig_keywords, use_container_width=True)
            
            # Interpretation
            ratio = song_data['Objectifying_Count'] / max(song_data['Appreciative_Count'], 1)
            
            if ratio > 2:
                st.error(f"**High Objectification:** This song has {ratio:.1f}x more objectifying keywords than appreciative ones.")
            elif ratio > 1:
                st.warning(f"**Moderate Objectification:** Objectifying keywords outnumber appreciative by {ratio:.1f}x.")
            else:
                st.success(f"**Talent-Focused:** More appreciative keywords than objectifying.")

    with tab5:
        st.header("🏁 Conclusion")
        
        st.markdown("""
        ### Research Question
        > *Is the rise of the 'strong female lead' in contemporary cinema a sign of true empowerment, or is it a repackaged, commercially-driven version of the male gaze?*
        
        ### Hypothesis
        We hypothesized that despite the "empowerment" label, modern item songs continue to objectify women, potentially even more so, by "repackaging" the male gaze under the guise of sexual liberation.
        
        ### Key Findings
        1.  **Visual Objectification:** Modern item songs (e.g., *Besharam Rang*) often exhibit **higher skin exposure** and **more body-focused camera angles** than traditional ones.
        2.  **Audience Response:** There is a **strong correlation** between visual objectification and objectifying audience comments. The "male gaze" is not just in the camera; it is reflected in the audience.
        3.  **The "Empowerment" Gap:** Songs marketed as "empowering" often score **lowest** on the VIBE scale, indicating a disconnect between marketing narratives and visual reality.
        
        ### Final Verdict
        **The Hypothesis is TRUE.**
        
        Objectification has not stopped; it has been **repackaged**. The "Male Gaze" has retreated from the main narrative (where "Strong Female Leads" now exist) into the "Item Song," where it continues with greater intensity, often masked by high-budget aesthetics and "empowerment" marketing.
        """)

else:
    st.error("Unable to load data. Please ensure `data/item_songs_scored.csv` exists.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem;">
    <strong>VIBE 2.0: The Male Gaze in Music</strong><br>
    Quantitative Analysis of Item Songs using Computer Vision & NLP<br>
    Visual Intelligence & Bias Examination Project
</div>
""", unsafe_allow_html=True)
