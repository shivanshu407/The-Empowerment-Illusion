import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load data
@st.cache_data
def load_data():
    scores_df = pd.read_csv("data/empowerment_scores.csv")
    return scores_df

df = load_data()

# Page config
st.set_page_config(
    page_title="VIBE 3.0: Empowerment Illusion Audit",
    page_icon="🎬",
    layout="wide"
)

# Title
st.title("🎬 VIBE 3.0: The Empowerment Illusion Audit")
st.markdown("### Interactive Research Dashboard")

st.markdown("---")

# Key Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Films Analyzed", len(df))

with col2:
    avg_score = df['Empowerment_Score'].mean()
    st.metric("Avg Empowerment Score", f"{avg_score:.1f}/100")

with col3:
    top_film = df.loc[df['Empowerment_Score'].idxmax(), 'Title']
    st.metric("Most Empowered", top_film)

with col4:
    lowest_film = df.loc[df['Empowerment_Score'].idxmin(), 'Title']
    st.metric("Most Objectified", lowest_film)

st.markdown("---")

# Main visualization tabs
tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "🏆 Rankings", "📈 Comparisons", "🔬 Deep Dive"])

with tab1:
    st.header("Empowerment Score Distribution")
    
    # Histogram
    fig = px.histogram(
        df, 
        x='Empowerment_Score',
        nbins=15,
        title="Distribution of Empowerment Scores Across All Films",
        color_discrete_sequence=['#E63946']
    )
    fig.update_layout(
        xaxis_title="Empowerment Score (0-100)",
        yaxis_title="Number of Films",
        showlegend=False,
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Scatter: Body/Face Ratio vs Skin Exposure
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Visual Metrics Correlation")
        fig2 = px.scatter(
            df,
            x='Body_Face_Ratio',
            y='Skin_Exposure_Pct',
            color='Category',
            size='Empowerment_Score',
            hover_data=['Title', 'Country'],
            title="Body-to-Face Ratio vs Skin Exposure",
            color_discrete_map={
                'Empowered_Female_Lead': '#2A9D8F',
                'Traditional_Female_Lead': '#E76F51',
                'Male_Action_Hero': '#264653'
            }
        )
        fig2.update_layout(height=400)
        st.plotly_chart(fig2, use_container_width=True)
    
    with col2:
        st.subheader("Category Breakdown")
        category_avg = df.groupby('Category')['Empowerment_Score'].mean().reset_index()
        category_avg = category_avg.sort_values('Empowerment_Score', ascending=True)
        
        fig3 = px.bar(
            category_avg,
            x='Empowerment_Score',
            y='Category',
            orientation='h',
            title="Average Empowerment Score by Category",
            color='Empowerment_Score',
            color_continuous_scale='RdYlGn'
        )
        fig3.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig3, use_container_width=True)

with tab2:
    st.header("🏆 Complete Rankings")
    
    # Top 10
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top 10 Most Empowered")
        top_10 = df.nlargest(10, 'Empowerment_Score')[['Title', 'Category', 'Empowerment_Score', 'Country']]
        for idx, row in top_10.iterrows():
            score = row['Empowerment_Score']
            color = "#2A9D8F" if score > 70 else "#F4A261"
            st.markdown(
                f"""
                <div style="background-color: {color}; padding: 10px; margin: 5px 0; border-radius: 5px;">
                    <strong>{row['Title']}</strong> ({row['Country']})<br>
                    <small>{row['Category']}</small><br>
                    Score: <strong>{score:.1f}/100</strong>
                </div>
                """,
                unsafe_allow_html=True
            )
    
    with col2:
        st.subheader("Bottom 10 Most Objectified")
        bottom_10 = df.nsmallest(10, 'Empowerment_Score')[['Title', 'Category', 'Empowerment_Score', 'Country']]
        for idx, row in bottom_10.iterrows():
            score = row['Empowerment_Score']
            color = "#E63946" if score < 40 else "#E76F51"
            st.markdown(
                f"""
                <div style="background-color: {color}; padding: 10px; margin: 5px 0; border-radius: 5px; color: white;">
                    <strong>{row['Title']}</strong> ({row['Country']})<br>
                    <small>{row['Category']}</small><br>
                    Score: <strong>{score:.1f}/100</strong>
                </div>
                """,
                unsafe_allow_html=True
            )

with tab3:
    st.header("📈 Comparative Analysis")
    
    # Director Gender Impact
    st.subheader("Impact of Director Gender")
    
    director_stats = df.groupby('Director_Gender')['Empowerment_Score'].agg(['mean', 'count']).reset_index()
    
    fig4 = px.bar(
        director_stats,
        x='Director_Gender',
        y='mean',
        title="Average Empowerment Score by Director Gender",
        color='mean',
        color_continuous_scale='Viridis',
        text='count'
    )
    fig4.update_traces(texttemplate='n=%{text} films', textposition='outside')
    fig4.update_layout(yaxis_title="Average Empowerment Score", xaxis_title="Director Gender")
    st.plotly_chart(fig4, use_container_width=True)
    
    # Country Comparison
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Cross-Cultural Comparison")
        country_stats = df.groupby('Country')['Empowerment_Score'].mean().reset_index()
        
        fig5 = px.pie(
            country_stats,
            names='Country',
            values='Empowerment_Score',
            title="Score Distribution by Country"
        )
        st.plotly_chart(fig5, use_container_width=True)
    
    with col2:
        st.subheader("Marketing Claims vs Reality")
        
        marketing_df = df[df['Empowerment_Marketing'].notna()]
        if len(marketing_df) > 0:
            marketing_stats = marketing_df.groupby('Empowerment_Marketing')['Empowerment_Score'].mean().reset_index()
            
            fig6 = px.bar(
                marketing_stats,
                x='Empowerment_Marketing',
                y='Empowerment_Score',
                title="Score by Marketing Level",
                color='Empowerment_Score',
                color_continuous_scale='Blues'
            )
            st.plotly_chart(fig6, use_container_width=True)
        else:
            st.info("No marketing data available for comparison")

with tab4:
    st.header("🔬 Deep Dive: Explore Individual Films")
    
    # Film selector
    selected_film = st.selectbox("Select a film to analyze:", df['Title'].dropna().unique())
    
    film_data = df[df['Title'] == selected_film].iloc[0]
    
    # Display film details
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Empowerment Score", f"{film_data['Empowerment_Score']:.1f}/100")
        st.write(f"**Category:** {film_data['Category']}")
        st.write(f"**Country:** {film_data['Country']}")
        st.write(f"**Year:** {int(film_data['Year'])}")
    
    with col2:
        st.metric("Body-to-Face Ratio", f"{film_data['Body_Face_Ratio']:.2f}")
        st.write(f"**Director:** {film_data['Director_Gender']}")
        st.write(f"**Writer:** {film_data['Writer_Gender']}")
    
    with col3:
        st.metric("Skin Exposure", f"{film_data['Skin_Exposure_Pct']:.1f}%")
        if pd.notna(film_data['Empowerment_Marketing']):
            st.write(f"**Marketing:** {film_data['Empowerment_Marketing']}")
    
    st.markdown("---")
    
    # Comparison with category average
    st.subheader("How does this film compare to its category?")
    
    category = film_data['Category']
    category_df = df[df['Category'] == category]
    
    comparison_data = pd.DataFrame({
        'Metric': ['Empowerment Score', 'Body/Face Ratio', 'Skin Exposure %'],
        'This Film': [
            film_data['Empowerment_Score'],
            film_data['Body_Face_Ratio'],
            film_data['Skin_Exposure_Pct']
        ],
        'Category Average': [
            category_df['Empowerment_Score'].mean(),
            category_df['Body_Face_Ratio'].mean(),
            category_df['Skin_Exposure_Pct'].mean()
        ]
    })
    
    fig7 = px.bar(
        comparison_data,
        x='Metric',
        y=['This Film', 'Category Average'],
        barmode='group',
        title=f"{selected_film} vs {category} Average"
    )
    st.plotly_chart(fig7, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("**VIBE 3.0: Visual Intelligence & Bias Examination Project**")
st.markdown("*Research Question: Is the 'strong female lead' genuine empowerment or repackaged male gaze?*")
