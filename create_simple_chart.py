import matplotlib.pyplot as plt
import numpy as np

# Create a simple, clean comparison chart
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 8))

# Set clean style
plt.style.use('default')
fig.patch.set_facecolor('white')

# 1. Main Finding - Objectification Awareness
songs = ['1993\n"Choli Ke Peeche"', '2022\n"Besharam Rang"']
awareness = [1.3, 0.1]
colors = ['#e74c3c', '#27ae60']

bars = ax1.bar(songs, awareness, color=colors, alpha=0.8, 
               edgecolor='black', linewidth=2, width=0.6)

ax1.set_ylabel('Objectification Awareness (%)', fontsize=14, fontweight='bold')
ax1.set_title('CRITICAL FINDING\nObjectification Awareness Declined 13.4x', 
              fontsize=16, fontweight='bold', pad=30)

# Add value labels on bars
for bar, value in zip(bars, awareness):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.08,
             f'{value}%', ha='center', va='bottom', 
             fontsize=16, fontweight='bold')

ax1.set_ylim(0, 1.8)
ax1.grid(True, alpha=0.3, linestyle='--')
ax1.tick_params(axis='x', labelsize=12)
ax1.tick_params(axis='y', labelsize=12)

# Add emphasis
ax1.text(0.5, 0.6, 'REPACKAGING\nSUCCESS', ha='center', va='center',
         transform=ax1.transAxes, fontsize=14, fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.5", facecolor="gold", alpha=0.9))

# 2. Sentiment Comparison
categories = ['Positive Sentiment', 'Critical Awareness']
values_1993 = [7.4, 1.3]
values_2022 = [78.4, 0.1]

x = np.arange(len(categories))
width = 0.35

bars1 = ax2.bar(x - width/2, values_1993, width, label='1993', 
                alpha=0.8, color='#e74c3c')
bars2 = ax2.bar(x + width/2, values_2022, width, label='2022', 
                alpha=0.8, color='#27ae60')

ax2.set_ylabel('Percentage (%)', fontsize=14, fontweight='bold')
ax2.set_title('RECEPTION TRANSFORMATION\nCriticism → Celebration', 
              fontsize=16, fontweight='bold', pad=30)
ax2.set_xticks(x)
ax2.set_xticklabels(categories, fontsize=12)
ax2.legend(fontsize=12)
ax2.grid(True, alpha=0.3, linestyle='--')

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 1,
                 f'{height}%', ha='center', va='bottom', 
                 fontsize=11, fontweight='bold')

# Main title
fig.suptitle('VIBE PROJECT: Has Objectification Stopped or Been Repackaged?', 
             fontsize=20, fontweight='bold', y=0.95)

# Add conclusion
fig.text(0.5, 0.02, 
         'CONCLUSION: Same objectification techniques, opposite audience reception = SUCCESSFUL REPACKAGING',
         ha='center', fontsize=14, fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.8))

plt.tight_layout()
plt.subplots_adjust(top=0.85, bottom=0.15)
plt.savefig('SIMPLE_COMPARISON_CHART.png', dpi=300, bbox_inches='tight', 
            facecolor='white')
plt.show()

print("\n" + "="*50)
print("SIMPLE COMPARISON CHART CREATED!")
print("="*50)
print("Shows the two most important findings:")
print("1. 13.4x decrease in objectification awareness")
print("2. 10.6x increase in positive sentiment")
print("="*50)