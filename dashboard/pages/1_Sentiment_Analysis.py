import streamlit as st
import plotly.express as px
import pandas as pd
from utils import load_data

st.set_page_config(page_title="Sentiment Analysis", page_icon="📊", layout="wide")

st.title("📊 Sentiment Analysis")

# Load Data
choli_df, besharam_df = load_data()

# Load Aggregated Data
try:
    aggregated_df = pd.read_csv('data/item_songs_scored.csv')
except:
    aggregated_df = pd.DataFrame()

tab1, tab2, tab3 = st.tabs(["All Songs Overview", "Besharam Rang (2022)", "Choli Ke Peeche (1993)"])

with tab1:
    st.header("Sentiment & Gaze Analysis: All Songs")
    if not aggregated_df.empty:
        # Sort by Gaze Score
        aggregated_df = aggregated_df.sort_values('Gaze_Score', ascending=False)
        
        # Bar Chart: Gaze Score
        fig_all = px.bar(
            aggregated_df, 
            x='Song_Title', 
            y='Gaze_Score',
            title='Audience Objectification (Gaze Score) Across All Songs',
            color='Gaze_Score',
            color_continuous_scale='Reds',
            labels={'Gaze_Score': 'Gaze Score (Higher = More Objectifying)'}
        )
        st.plotly_chart(fig_all, use_container_width=True)
        
        st.markdown("### Comment Sentiment Breakdown")
        
        # Scatter Plot: Objectification vs Appreciation
        fig_scatter = px.scatter(
            aggregated_df,
            x='Objectification_Pct',
            y='Aesthetic_Appreciation_Pct',
            size='Total_Comments',
            hover_name='Song_Title',
            color='Gaze_Score',
            title='Objectification vs. Appreciation %',
            labels={
                'Objectification_Pct': '% Objectifying Comments',
                'Aesthetic_Appreciation_Pct': '% Appreciative Comments'
            }
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
        
    else:
        st.warning("Aggregated data not found (data/item_songs_scored.csv)")

with tab1:
    st.header("Besharam Rang Sentiment")
    if not besharam_df.empty:
        # Pie Chart
        fig_pie = px.pie(besharam_df, names='Sentiment', title='Sentiment Distribution', hole=0.4,
                         color_discrete_map={'Positive':'#00CC96', 'Negative':'#EF553B', 'Neutral':'#636EFA'})
        st.plotly_chart(fig_pie, use_container_width=True)
        
        # Timeline
        if 'Date' in besharam_df.columns:
            st.subheader("Sentiment Over Time")
            # Group by day and sentiment
            daily_sentiment = besharam_df.groupby([pd.Grouper(key='Date', freq='D'), 'Sentiment']).size().reset_index(name='Count')
            fig_line = px.line(daily_sentiment, x='Date', y='Count', color='Sentiment', title='Daily Comment Volume by Sentiment',
                               color_discrete_map={'Positive':'#00CC96', 'Negative':'#EF553B', 'Neutral':'#636EFA'})
            st.plotly_chart(fig_line, use_container_width=True)
    else:
        st.warning("No data available.")

with tab2:
    st.header("Choli Ke Peeche Sentiment")
    if not choli_df.empty:
        # Pie Chart
        fig_pie_choli = px.pie(choli_df, names='Sentiment', title='Sentiment Distribution', hole=0.4,
                               color_discrete_map={'Positive':'#00CC96', 'Negative':'#EF553B', 'Neutral':'#636EFA'})
        st.plotly_chart(fig_pie_choli, use_container_width=True)
        
        # Themes Analysis
        st.subheader("Theme Analysis")
        # Split themes (comma separated) and count
        all_themes = []
        for themes in choli_df['Themes'].dropna():
            all_themes.extend([t.strip() for t in themes.split(',')])
        
        if all_themes:
            theme_counts = pd.Series(all_themes).value_counts().reset_index()
            theme_counts.columns = ['Theme', 'Count']
            fig_bar = px.bar(theme_counts, x='Theme', y='Count', title='Dominant Themes', color='Count')
            st.plotly_chart(fig_bar, use_container_width=True)
    else:
        st.warning("No data available.")
