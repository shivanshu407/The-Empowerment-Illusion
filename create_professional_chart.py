import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px

# Create professional comparison dashboard
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        "Objectification Awareness: 13.4x Decline",
        "Sentiment Distribution: Criticism → Celebration", 
        "Comment Volume & Critical Engagement",
        "Key Statistics Summary"
    ),
    specs=[[{"type": "bar"}, {"type": "bar"}],
           [{"type": "bar"}, {"type": "table"}]],
    vertical_spacing=0.12,
    horizontal_spacing=0.08
)

# 1. Main Finding - Objectification Awareness
fig.add_trace(
    go.Bar(
        x=['1993 "Choli Ke Peeche"', '2022 "Besharam Rang"'],
        y=[1.3, 0.1],
        text=['1.3%', '0.1%'],
        textposition='outside',
        textfont=dict(size=16, color='black'),
        marker=dict(
            color=['#FF6B6B', '#4ECDC4'],
            line=dict(color='black', width=2)
        ),
        name="Objectification Awareness",
        showlegend=False
    ),
    row=1, col=1
)

# 2. Sentiment Distribution
categories = ['Positive', 'Negative', 'Neutral']
fig.add_trace(
    go.Bar(
        x=categories,
        y=[7.4, 0.6, 92.0],
        name='1993',
        marker_color='#FF6B6B',
        text=[f'{v}%' for v in [7.4, 0.6, 92.0]],
        textposition='outside'
    ),
    row=1, col=2
)

fig.add_trace(
    go.Bar(
        x=categories,
        y=[78.4, 2.9, 18.7],
        name='2022',
        marker_color='#4ECDC4',
        text=[f'{v}%' for v in [78.4, 2.9, 18.7]],
        textposition='outside'
    ),
    row=1, col=2
)

# 3. Comment Volume & Engagement
metrics = ['Total Comments<br>(Thousands)', 'Critical Comments', 'Controversy<br>Mentions']
fig.add_trace(
    go.Bar(
        x=metrics,
        y=[1.495, 20, 1],  # Scaled for visualization
        name='1993',
        marker_color='#FF6B6B',
        text=['1,495', '20', '0.1%'],
        textposition='outside'
    ),
    row=2, col=1
)

fig.add_trace(
    go.Bar(
        x=metrics,
        y=[13.709, 14, 0],  # Scaled for visualization
        name='2022',
        marker_color='#4ECDC4',
        text=['13,709', '14', '~0%'],
        textposition='outside'
    ),
    row=2, col=1
)

# 4. Statistics Table
fig.add_trace(
    go.Table(
        header=dict(
            values=['<b>METRIC</b>', '<b>1993</b>', '<b>2022</b>', '<b>CHANGE</b>'],
            fill_color='#4472C4',
            font=dict(color='white', size=12),
            align='center',
            height=30
        ),
        cells=dict(
            values=[
                ['Total Comments', 'Objectification Awareness', 'Positive Sentiment', 'Controversy Discussion', 'Critical Tone'],
                ['1,495', '1.3%', '7.4%', '0.1%', 'Present'],
                ['13,709', '0.1%', '78.4%', '~0%', 'Absent'],
                ['+9.2x', '-13.4x', '+10.6x', '-100%', 'Eliminated']
            ],
            fill_color=[['white']*5, ['white']*5, ['white']*5, ['#FFB6C1', '#FFB6C1', '#90EE90', '#FFB6C1', '#FFB6C1']],
            font=dict(size=11),
            align='center',
            height=25
        )
    ),
    row=2, col=2
)

# Update layout
fig.update_layout(
    title=dict(
        text="<b>VIBE PROJECT: Comment Analysis Comparison<br>1993 vs 2022 - Has Objectification Stopped or Been Repackaged?</b>",
        x=0.5,
        font=dict(size=20),
        pad=dict(t=20, b=20)
    ),
    height=800,
    width=1400,
    showlegend=True,
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1
    ),
    font=dict(family="Arial, sans-serif", size=12),
    plot_bgcolor='white',
    paper_bgcolor='white'
)

# Update axes
fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')

# Add annotations for key insights
fig.add_annotation(
    text="<b>REPACKAGING<br>SUCCESS</b>",
    x=0.5, y=1.3,
    xref="x", yref="y",
    xanchor="center",
    showarrow=True,
    arrowhead=2,
    arrowsize=1,
    arrowcolor="red",
    bgcolor="yellow",
    bordercolor="black",
    borderwidth=2,
    row=1, col=1
)

# Save as high-quality image
fig.write_html("PROFESSIONAL_COMPARISON_CHART.html")
fig.write_image("PROFESSIONAL_COMPARISON_CHART.png", width=1400, height=800, scale=2)

print("✅ PROFESSIONAL COMPARISON CHART CREATED!")
print("📊 Files generated:")
print("   • PROFESSIONAL_COMPARISON_CHART.html (Interactive)")
print("   • PROFESSIONAL_COMPARISON_CHART.png (High-res image)")
print("\n🎯 Key findings visualized:")
print("   • Clean, professional layout")
print("   • Interactive web-based chart")
print("   • Publication-quality graphics")
print("   • Clear statistical summary")