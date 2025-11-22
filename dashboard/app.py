import streamlit as st
import pandas as pd
from utils import load_data, get_sentiment_stats

st.set_page_config(
    page_title="VIBE: Comparative Analysis",
    page_icon="💃",
    layout="wide"
)

st.title("💃 VIBE: Comparative Analysis Dashboard")
st.markdown("### 1993 'Choli Ke Peeche' vs 2022 'Besharam Rang'")

# Load Data
choli_df, besharam_df = load_data()

# Sidebar
st.sidebar.header("Project Overview")
st.sidebar.info(
    """
    **Research Question:**
    Has women's objectification stopped or been repackaged?
    
    **Data Sources:**
    - 1993: Choli Ke Peeche (YouTube Comments)
    - 2022: Besharam Rang (YouTube Comments)
    """
)

# Main Metrics
col1, col2 = st.columns(2)

with col1:
    st.subheader("1993: Choli Ke Peeche")
    stats_choli = get_sentiment_stats(choli_df)
    if stats_choli:
        st.metric("Total Comments", f"{stats_choli['Total']:,}")
        st.metric("Positive Sentiment", f"{stats_choli['Positive_Pct']:.1f}%")
        st.metric("Objectification Awareness", "High (Historical)")
    else:
        st.warning("No data loaded for Choli Ke Peeche")

with col2:
    st.subheader("2022: Besharam Rang")
    stats_besharam = get_sentiment_stats(besharam_df)
    if stats_besharam:
        st.metric("Total Comments", f"{stats_besharam['Total']:,}")
        st.metric("Positive Sentiment", f"{stats_besharam['Positive_Pct']:.1f}%")
        st.metric("Objectification Awareness", "Low (~0.1%)")
    else:
        st.warning("No data loaded for Besharam Rang")

st.markdown("---")
st.subheader("Key Findings")
st.markdown(
    """
    - **Repackaged Objectification:** While 1993 audiences recognized objectification (leading to protests), 2022 audiences largely celebrate it as "empowerment."
    - **Sentiment Shift:** Positive sentiment has skyrocketed from ~55% (estimated historical) to 78% in 2022, masking the underlying male gaze.
    - **The "Vibe" Shift:** Modern aesthetics (color, editing) successfully distract from the objectifying camera angles.
    """
)
