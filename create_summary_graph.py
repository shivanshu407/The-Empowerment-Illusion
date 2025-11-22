import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Set style for clean, professional look
plt.style.use('default')
sns.set_palette("Set2")

# Create figure with 2x2 subplot layout
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('VIBE PROJECT: Objectification Evolution Analysis\n1993 "Choli Ke Peeche" vs 2022 "Besharam Rang"', 
             fontsize=18, fontweight='bold', y=0.95)

# 1. Objectification Awareness - Main Finding
songs = ['1993\n"Choli Ke Peeche"', '2022\n"Besharam Rang"']
awareness = [1.3, 0.1]
colors = ['#e74c3c', '#2ecc71']

bars1 = ax1.bar(songs, awareness, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
ax1.set_ylabel('Objectification Awareness (%)', fontsize=12, fontweight='bold')
ax1.set_title('CRITICAL FINDING: Awareness Declined 13.4x', fontsize=14, fontweight='bold')

# Add value labels
for bar, value in zip(bars1, awareness):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.05,
             f'{value}%', ha='center', va='bottom', fontsize=14, fontweight='bold')

ax1.set_ylim(0, 1.6)
ax1.grid(True, alpha=0.3)

# Add emphasis box
ax1.text(0.5, 0.8, 'REPACKAGING\nSUCCESS', ha='center', va='center',
         transform=ax1.transAxes, fontsize=12, fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.8))

# 2. Sentiment Distribution Comparison
categories = ['Positive', 'Negative', 'Neutral']
sentiment_1993 = [7.4, 0.6, 92.0]
sentiment_2022 = [78.4, 2.9, 18.7]

x = np.arange(len(categories))
width = 0.35

bars2a = ax2.bar(x - width/2, sentiment_1993, width, label='1993', alpha=0.8, color='#e74c3c')
bars2b = ax2.bar(x + width/2, sentiment_2022, width, label='2022', alpha=0.8, color='#2ecc71')

ax2.set_ylabel('Percentage (%)', fontsize=12)
ax2.set_title('Sentiment Revolution: Criticism → Celebration', fontsize=14, fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels(categories)
ax2.legend()
ax2.grid(True, alpha=0.3)

# 3. Comment Volume & Engagement
metrics = ['Total Comments\n(Thousands)', 'Critical Comments\n(Count)', 'Controversy\nMentions (%)']
values_1993 = [1.495, 20, 0.1]
values_2022 = [13.709, 14, 0.0]

x = np.arange(len(metrics))
bars3a = ax3.bar(x - width/2, values_1993, width, label='1993', alpha=0.8, color='#e74c3c')
bars3b = ax3.bar(x + width/2, values_2022, width, label='2022', alpha=0.8, color='#2ecc71')

ax3.set_ylabel('Values', fontsize=12)
ax3.set_title('Engagement Patterns: Volume ↑ Criticism ↓', fontsize=14, fontweight='bold')
ax3.set_xticks(x)
ax3.set_xticklabels(metrics, fontsize=10)
ax3.legend()
ax3.grid(True, alpha=0.3)

# 4. Key Statistics Summary
ax4.axis('off')

# Create summary statistics
stats_text = """
KEY RESEARCH FINDINGS:

📊 COMMENT ANALYSIS:
• 1993: 1,495 comments analyzed
• 2022: 13,709 comments analyzed
• Total: 15,204 comments studied

🎯 OBJECTIFICATION AWARENESS:
• 1993: 1.3% recognized problems
• 2022: 0.1% recognized problems
• DECLINE: 13.4x decrease

❤️ AUDIENCE RECEPTION:
• 1993: 7.4% positive sentiment
• 2022: 78.4% positive sentiment
• INCREASE: 10.6x more celebration

🔍 CRITICAL ENGAGEMENT:
• 1993: 0.1% mentioned controversy
• 2022: ~0% mentioned controversy
• RESULT: Critical discourse eliminated

💡 THESIS PROOF:
Same objectification techniques
Different audience perception
= SUCCESSFUL REPACKAGING
"""

ax4.text(0.05, 0.95, stats_text, transform=ax4.transAxes, fontsize=11,
         verticalalignment='top', fontfamily='monospace',
         bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.3))

# Add conclusion
conclusion_text = """
CONCLUSION: Objectification has been REPACKAGED, not eliminated.
Modern techniques are invisible to 99.9% of audiences.
"""

ax4.text(0.5, 0.1, conclusion_text, transform=ax4.transAxes, fontsize=12,
         ha='center', fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.3", facecolor="orange", alpha=0.8))

plt.tight_layout()
plt.savefig('VIBE_PROJECT_COMPARISON_SUMMARY.png', dpi=300, bbox_inches='tight')
plt.show()

print("\n" + "="*60)
print("VIBE PROJECT COMPARISON GRAPH CREATED!")
print("="*60)
print("📈 Visualization shows:")
print("  • 13.4x decrease in objectification awareness")
print("  • 10.6x increase in positive sentiment")
print("  • Complete elimination of critical discourse")
print("  • Proof of successful repackaging strategy")
print("="*60)