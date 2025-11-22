import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Set clean style
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'
plt.rcParams['font.size'] = 11

# Create figure with proper spacing
fig = plt.figure(figsize=(18, 12))

# Create custom grid layout with better spacing
gs = fig.add_gridspec(3, 4, 
                      height_ratios=[1, 1, 0.3],
                      width_ratios=[1, 1, 1, 1],
                      hspace=0.4, 
                      wspace=0.3,
                      left=0.08, 
                      right=0.95, 
                      top=0.9, 
                      bottom=0.15)

# Main title
fig.suptitle('VIBE PROJECT: Comment Analysis Comparison\n1993 "Choli Ke Peeche" vs 2022 "Besharam Rang"', 
             fontsize=20, fontweight='bold', y=0.95)

# 1. MAIN FINDING - Objectification Awareness
ax1 = fig.add_subplot(gs[0, :2])
songs = ['1993\nCholi Ke Peeche\n(1,495 comments)', '2022\nBesharam Rang\n(13,709 comments)']
awareness = [1.3, 0.1]
colors = ['#FF6B6B', '#4ECDC4']

bars = ax1.bar(songs, awareness, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5, width=0.6)
ax1.set_ylabel('Objectification Awareness (%)', fontsize=13, fontweight='bold')
ax1.set_title('KEY FINDING: Critical Awareness Declined 13.4x', fontsize=16, fontweight='bold', pad=20)

# Add value labels
for bar, value in zip(bars, awareness):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.05,
             f'{value}%', ha='center', va='bottom', fontsize=14, fontweight='bold')

ax1.set_ylim(0, 1.6)
ax1.grid(True, alpha=0.3, linestyle='--')
ax1.tick_params(axis='x', labelsize=10)

# Add insight box
ax1.text(0.5, 0.7, 'OBJECTIFICATION\nREPACKAGED\nSUCCESSFULLY', 
         ha='center', va='center', transform=ax1.transAxes, 
         fontsize=12, fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.4", facecolor="yellow", alpha=0.8, edgecolor='black'))

# 2. Sentiment Distribution
ax2 = fig.add_subplot(gs[0, 2:])
categories = ['Positive', 'Negative', 'Neutral']
sentiment_1993 = [7.4, 0.6, 92.0]
sentiment_2022 = [78.4, 2.9, 18.7]

x = np.arange(len(categories))
width = 0.35

bars1 = ax2.bar(x - width/2, sentiment_1993, width, label='1993', alpha=0.8, color='#FF6B6B')
bars2 = ax2.bar(x + width/2, sentiment_2022, width, label='2022', alpha=0.8, color='#4ECDC4')

ax2.set_ylabel('Percentage (%)', fontsize=13)
ax2.set_title('Sentiment Revolution', fontsize=16, fontweight='bold', pad=20)
ax2.set_xticks(x)
ax2.set_xticklabels(categories, fontsize=11)
ax2.legend(fontsize=11)
ax2.grid(True, alpha=0.3, linestyle='--')

# Add annotations for key changes
ax2.annotate('10.6x\nIncrease', xy=(0, 50), xytext=(0.3, 60),
            arrowprops=dict(arrowstyle='->', color='green', lw=2),
            fontsize=10, fontweight='bold', color='green', ha='center')

# 3. Critical Engagement Metrics
ax3 = fig.add_subplot(gs[1, :2])
metrics = ['Objectification\nAwareness (%)', 'Controversy\nMentions (%)', 'Critical Comments\n(Count)']
values_1993 = [1.3, 0.1, 20]
values_2022 = [0.1, 0.0, 14]

# Normalize the critical comments for better visualization
values_1993_norm = [1.3, 0.1, 1.3]  # 20/15 ≈ 1.3% relative scale
values_2022_norm = [0.1, 0.0, 0.1]  # 14/140 ≈ 0.1% relative scale

x = np.arange(len(metrics))
width = 0.35

bars1 = ax3.bar(x - width/2, values_1993_norm, width, label='1993', alpha=0.8, color='#FF6B6B')
bars2 = ax3.bar(x + width/2, values_2022_norm, width, label='2022', alpha=0.8, color='#4ECDC4')

ax3.set_ylabel('Relative Values (%)', fontsize=13)
ax3.set_title('Critical Engagement Collapse', fontsize=16, fontweight='bold', pad=20)
ax3.set_xticks(x)
ax3.set_xticklabels(metrics, fontsize=10)
ax3.legend(fontsize=11)
ax3.grid(True, alpha=0.3, linestyle='--')

# 4. Key Statistics Panel
ax4 = fig.add_subplot(gs[1, 2:])
ax4.axis('off')

# Create clean statistics table
stats_data = [
    ['METRIC', '1993', '2022', 'CHANGE'],
    ['Total Comments', '1,495', '13,709', '+9.2x'],
    ['Objectification Awareness', '1.3%', '0.1%', '-13.4x'],
    ['Positive Sentiment', '7.4%', '78.4%', '+10.6x'],
    ['Controversy Discussion', '0.1%', '~0%', '-100%'],
    ['Critical Tone', 'Present', 'Absent', 'Eliminated']
]

# Create table with better formatting
y_start = 0.9
y_step = 0.15
for i, row in enumerate(stats_data):
    y_pos = y_start - i * y_step
    
    # Header row styling
    if i == 0:
        for j, cell in enumerate(row):
            ax4.text(j * 0.25, y_pos, cell, fontsize=12, fontweight='bold',
                    ha='center', va='center',
                    bbox=dict(boxstyle="round,pad=0.2", facecolor="#4472C4", 
                             edgecolor='black', alpha=0.8),
                    color='white')
    else:
        for j, cell in enumerate(row):
            # Color code the change column
            if j == 3:  # Change column
                if '+' in cell:
                    bg_color = '#90EE90'  # Light green
                elif '-' in cell:
                    bg_color = '#FFB6C1'  # Light red
                else:
                    bg_color = '#F0F0F0'  # Light gray
            else:
                bg_color = 'white'
            
            ax4.text(j * 0.25, y_pos, cell, fontsize=11, ha='center', va='center',
                    bbox=dict(boxstyle="round,pad=0.2", facecolor=bg_color, 
                             edgecolor='gray', alpha=0.8))

ax4.set_title('Statistical Summary', fontsize=16, fontweight='bold', pad=20)

# 5. Conclusion Panel (Bottom)
ax5 = fig.add_subplot(gs[2, :])
ax5.axis('off')

conclusion_text = """
RESEARCH CONCLUSION: Objectification techniques EVOLVED rather than disappeared.
Modern audiences celebrate content that previous generations recognized as problematic.
This represents successful "repackaging" - making objectification invisible and unrecognizable.
"""

ax5.text(0.5, 0.5, conclusion_text, ha='center', va='center', 
         transform=ax5.transAxes, fontsize=14, fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", 
                  edgecolor='navy', alpha=0.9, linewidth=2))

# Save with high quality
plt.savefig('CLEAN_COMPARISON_GRAPH.png', dpi=300, bbox_inches='tight', 
            facecolor='white', edgecolor='none')
plt.show()

print("\n" + "="*70)
print("CLEAN COMPARISON GRAPH CREATED SUCCESSFULLY!")
print("="*70)
print("Key improvements:")
print("• Proper spacing and layout")
print("• Clear, non-overlapping text")
print("• Professional formatting")
print("• Clean statistical summary")
print("• High-resolution output")
print("="*70)