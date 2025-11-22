"""
Twitter vs YouTube Platform Comparison for VIBE Project
=======================================================
Generates comprehensive comparison visualizations and analysis
between Twitter/X and YouTube discourse on 'Besharam Rang'.

Usage:
    python compare_platforms.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
import os
from datetime import datetime


class PlatformComparator:
    """Compare sentiment and discourse across Twitter and YouTube."""
    
    def __init__(self, twitter_file: str, youtube_file: str):
        """
        Initialize comparator.
        
        Args:
            twitter_file: Path to Twitter analyzed CSV
            youtube_file: Path to YouTube analyzed CSV
        """
        self.twitter_file = twitter_file
        self.youtube_file = youtube_file
        self.twitter_df = None
        self.youtube_df = None
        self.comparison_results = {}
    
    def load_data(self):
        """Load data from both platforms."""
        print("📂 Loading platform data...")
        
        # Load Twitter data
        if os.path.exists(self.twitter_file):
            self.twitter_df = pd.read_csv(self.twitter_file, encoding='utf-8-sig')
            print(f"   ✅ Twitter: {len(self.twitter_df)} items")
        else:
            print(f"   ⚠️  Twitter data not found: {self.twitter_file}")
            self.twitter_df = pd.DataFrame()
        
        # Load YouTube data
        if os.path.exists(self.youtube_file):
            self.youtube_df = pd.read_csv(self.youtube_file, encoding='utf-8-sig')
            print(f"   ✅ YouTube: {len(self.youtube_df)} items")
        else:
            print(f"   ⚠️  YouTube data not found: {self.youtube_file}")
            self.youtube_df = pd.DataFrame()
    
    def compare_sentiment_distribution(self):
        """Compare sentiment distribution across platforms."""
        print("\n📊 Comparing sentiment distribution...")
        
        if self.twitter_df.empty or self.youtube_df.empty:
            print("   ⚠️  Missing data for comparison")
            return
        
        # Get sentiment counts
        twitter_sentiment = self.twitter_df['sentiment'].value_counts(normalize=True) * 100
        youtube_sentiment = self.youtube_df['sentiment'].value_counts(normalize=True) * 100
        
        comparison = pd.DataFrame({
            'Twitter': twitter_sentiment,
            'YouTube': youtube_sentiment
        }).fillna(0)
        
        self.comparison_results['sentiment_distribution'] = comparison.to_dict()
        
        # Calculate differences
        for sentiment in ['positive', 'negative', 'neutral']:
            twitter_pct = comparison.loc[sentiment, 'Twitter'] if sentiment in comparison.index else 0
            youtube_pct = comparison.loc[sentiment, 'YouTube'] if sentiment in comparison.index else 0
            diff = twitter_pct - youtube_pct
            
            print(f"   {sentiment.capitalize():10} | Twitter: {twitter_pct:5.1f}% | YouTube: {youtube_pct:5.1f}% | Diff: {diff:+5.1f}%")
    
    def compare_critical_awareness(self):
        """Compare critical awareness across platforms."""
        print("\n🔍 Comparing critical awareness...")
        
        if self.twitter_df.empty or self.youtube_df.empty:
            return
        
        # Critical comment percentages
        twitter_critical = (self.twitter_df['is_critical'].sum() / len(self.twitter_df)) * 100
        youtube_critical = (self.youtube_df['is_critical'].sum() / len(self.youtube_df)) * 100
        
        # Theme mentions
        twitter_obj = (self.twitter_df['has_objectification'].sum() / len(self.twitter_df)) * 100
        youtube_obj = (self.youtube_df['has_objectification'].sum() / len(self.youtube_df)) * 100
        
        twitter_emp = (self.twitter_df['has_empowerment'].sum() / len(self.twitter_df)) * 100
        youtube_emp = (self.youtube_df['has_empowerment'].sum() / len(self.youtube_df)) * 100
        
        self.comparison_results['critical_awareness'] = {
            'critical_percentage': {'Twitter': twitter_critical, 'YouTube': youtube_critical},
            'objectification_mentions': {'Twitter': twitter_obj, 'YouTube': youtube_obj},
            'empowerment_mentions': {'Twitter': twitter_emp, 'YouTube': youtube_emp}
        }
        
        print(f"   Critical Comments:       Twitter: {twitter_critical:5.1f}% | YouTube: {youtube_critical:5.1f}%")
        print(f"   Objectification Mentions: Twitter: {twitter_obj:5.1f}% | YouTube: {youtube_obj:5.1f}%")
        print(f"   Empowerment Mentions:     Twitter: {twitter_emp:5.1f}% | YouTube: {youtube_emp:5.1f}%")
    
    def create_comparison_charts(self, output_dir: str = '.'):
        """Generate comparison visualizations."""
        print("\n📈 Creating comparison charts...")
        
        if self.twitter_df.empty or self.youtube_df.empty:
            print("   ⚠️  Cannot create charts without both datasets")
            return
        
        os.makedirs(output_dir, exist_ok=True)
        
        # Set style
        plt.style.use('seaborn-v0_8-darkgrid')
        
        # 1. Sentiment Distribution Comparison (Side-by-side bars)
        fig, ax = plt.subplots(figsize=(12, 6))
        
        sentiments = ['positive', 'negative', 'neutral']
        twitter_values = [
            (self.twitter_df['sentiment'] == s).sum() / len(self.twitter_df) * 100
            for s in sentiments
        ]
        youtube_values = [
            (self.youtube_df['sentiment'] == s).sum() / len(self.youtube_df) * 100
            for s in sentiments
        ]
        
        x = np.arange(len(sentiments))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, twitter_values, width, label='Twitter/X', color='#1DA1F2', alpha=0.8)
        bars2 = ax.bar(x + width/2, youtube_values, width, label='YouTube', color='#FF0000', alpha=0.8)
        
        ax.set_xlabel('Sentiment', fontsize=12, fontweight='bold')
        ax.set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
        ax.set_title('Sentiment Distribution: Twitter vs YouTube\n"Besharam Rang" (2022-2024)', 
                     fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels([s.capitalize() for s in sentiments])
        ax.legend(fontsize=11)
        ax.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.1f}%',
                       ha='center', va='bottom', fontsize=10)
        
        plt.tight_layout()
        sentiment_chart = os.path.join(output_dir, 'platform_sentiment_comparison.png')
        plt.savefig(sentiment_chart, dpi=300, bbox_inches='tight')
        print(f"   ✅ Sentiment comparison: {sentiment_chart}")
        plt.close()
        
        # 2. Critical Awareness Comparison (Grouped bars)
        fig, ax = plt.subplots(figsize=(12, 6))
        
        categories = ['Critical\nComments', 'Objectification\nMentions', 'Empowerment\nMentions']
        twitter_critical_values = [
            (self.twitter_df['is_critical'].sum() / len(self.twitter_df)) * 100,
            (self.twitter_df['has_objectification'].sum() / len(self.twitter_df)) * 100,
            (self.twitter_df['has_empowerment'].sum() / len(self.twitter_df)) * 100
        ]
        youtube_critical_values = [
            (self.youtube_df['is_critical'].sum() / len(self.youtube_df)) * 100,
            (self.youtube_df['has_objectification'].sum() / len(self.youtube_df)) * 100,
            (self.youtube_df['has_empowerment'].sum() / len(self.youtube_df)) * 100
        ]
        
        x = np.arange(len(categories))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, twitter_critical_values, width, label='Twitter/X', 
                      color='#1DA1F2', alpha=0.8)
        bars2 = ax.bar(x + width/2, youtube_critical_values, width, label='YouTube', 
                      color='#FF0000', alpha=0.8)
        
        ax.set_xlabel('Awareness Category', fontsize=12, fontweight='bold')
        ax.set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
        ax.set_title('Critical Awareness: Twitter vs YouTube\n"Besharam Rang" Analysis', 
                     fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(categories)
        ax.legend(fontsize=11)
        ax.grid(axis='y', alpha=0.3)
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.1f}%',
                       ha='center', va='bottom', fontsize=10)
        
        plt.tight_layout()
        critical_chart = os.path.join(output_dir, 'platform_critical_awareness_comparison.png')
        plt.savefig(critical_chart, dpi=300, bbox_inches='tight')
        print(f"   ✅ Critical awareness: {critical_chart}")
        plt.close()
        
        # 3. Platform Summary Dashboard
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Platform Comparison Dashboard: Twitter vs YouTube\n"Besharam Rang" Discourse Analysis', 
                     fontsize=16, fontweight='bold')
        
        # 3a. Dataset sizes
        platforms = ['Twitter/X', 'YouTube']
        sizes = [len(self.twitter_df), len(self.youtube_df)]
        colors = ['#1DA1F2', '#FF0000']
        bars = ax1.bar(platforms, sizes, color=colors, alpha=0.8)
        ax1.set_title('Dataset Size Comparison', fontweight='bold')
        ax1.set_ylabel('Number of Comments/Tweets')
        ax1.grid(axis='y', alpha=0.3)
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height):,}',
                    ha='center', va='bottom', fontweight='bold')
        
        # 3b. Average sentiment polarity
        avg_polarity = [
            self.twitter_df['polarity'].mean(),
            self.youtube_df['polarity'].mean()
        ]
        bars = ax2.barh(platforms, avg_polarity, color=colors, alpha=0.8)
        ax2.set_title('Average Sentiment Polarity', fontweight='bold')
        ax2.set_xlabel('Polarity Score (-1 to +1)')
        ax2.axvline(x=0, color='gray', linestyle='--', alpha=0.5)
        ax2.grid(axis='x', alpha=0.3)
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax2.text(width, bar.get_y() + bar.get_height()/2.,
                    f'{width:.3f}',
                    ha='left' if width > 0 else 'right',
                    va='center', fontweight='bold')
        
        # 3c. Positive vs Negative ratio
        twitter_pos_neg_ratio = (
            (self.twitter_df['sentiment'] == 'positive').sum() / 
            max((self.twitter_df['sentiment'] == 'negative').sum(), 1)
        )
        youtube_pos_neg_ratio = (
            (self.youtube_df['sentiment'] == 'positive').sum() / 
            max((self.youtube_df['sentiment'] == 'negative').sum(), 1)
        )
        
        ratios = [twitter_pos_neg_ratio, youtube_pos_neg_ratio]
        bars = ax3.bar(platforms, ratios, color=colors, alpha=0.8)
        ax3.set_title('Positive/Negative Ratio', fontweight='bold')
        ax3.set_ylabel('Ratio (Higher = More Positive)')
        ax3.axhline(y=1, color='gray', linestyle='--', alpha=0.5, label='Equal (1:1)')
        ax3.grid(axis='y', alpha=0.3)
        ax3.legend()
        for bar in bars:
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.2f}x',
                    ha='center', va='bottom', fontweight='bold')
        
        # 3d. Critical awareness percentage
        critical_pcts = [
            (self.twitter_df['is_critical'].sum() / len(self.twitter_df)) * 100,
            (self.youtube_df['is_critical'].sum() / len(self.youtube_df)) * 100
        ]
        bars = ax4.bar(platforms, critical_pcts, color=colors, alpha=0.8)
        ax4.set_title('Critical Awareness Level', fontweight='bold')
        ax4.set_ylabel('Percentage of Critical Comments (%)')
        ax4.grid(axis='y', alpha=0.3)
        for bar in bars:
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}%',
                    ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        dashboard_chart = os.path.join(output_dir, 'platform_comparison_dashboard.png')
        plt.savefig(dashboard_chart, dpi=300, bbox_inches='tight')
        print(f"   ✅ Comparison dashboard: {dashboard_chart}")
        plt.close()
    
    def generate_comparison_report(self, output_dir: str = '.'):
        """Generate comprehensive comparison report."""
        print("\n📝 Generating comparison report...")
        
        os.makedirs(output_dir, exist_ok=True)
        
        # Create comparison table
        comparison_data = {
            'Metric': [
                'Total Items',
                'Positive Sentiment (%)',
                'Negative Sentiment (%)',
                'Neutral Sentiment (%)',
                'Average Polarity',
                'Critical Comments (%)',
                'Objectification Mentions (%)',
                'Empowerment Mentions (%)',
                'Positive/Negative Ratio'
            ],
            'Twitter/X': [
                len(self.twitter_df),
                round((self.twitter_df['sentiment'] == 'positive').sum() / len(self.twitter_df) * 100, 2),
                round((self.twitter_df['sentiment'] == 'negative').sum() / len(self.twitter_df) * 100, 2),
                round((self.twitter_df['sentiment'] == 'neutral').sum() / len(self.twitter_df) * 100, 2),
                round(self.twitter_df['polarity'].mean(), 4),
                round((self.twitter_df['is_critical'].sum() / len(self.twitter_df)) * 100, 2),
                round((self.twitter_df['has_objectification'].sum() / len(self.twitter_df)) * 100, 2),
                round((self.twitter_df['has_empowerment'].sum() / len(self.twitter_df)) * 100, 2),
                round((self.twitter_df['sentiment'] == 'positive').sum() / 
                      max((self.twitter_df['sentiment'] == 'negative').sum(), 1), 2)
            ],
            'YouTube': [
                len(self.youtube_df),
                round((self.youtube_df['sentiment'] == 'positive').sum() / len(self.youtube_df) * 100, 2),
                round((self.youtube_df['sentiment'] == 'negative').sum() / len(self.youtube_df) * 100, 2),
                round((self.youtube_df['sentiment'] == 'neutral').sum() / len(self.youtube_df) * 100, 2),
                round(self.youtube_df['polarity'].mean(), 4),
                round((self.youtube_df['is_critical'].sum() / len(self.youtube_df)) * 100, 2),
                round((self.youtube_df['has_objectification'].sum() / len(self.youtube_df)) * 100, 2),
                round((self.youtube_df['has_empowerment'].sum() / len(self.youtube_df)) * 100, 2),
                round((self.youtube_df['sentiment'] == 'positive').sum() / 
                      max((self.youtube_df['sentiment'] == 'negative').sum(), 1), 2)
            ]
        }
        
        # Add difference column
        comparison_data['Difference (Twitter - YouTube)'] = [
            comparison_data['Twitter/X'][i] - comparison_data['YouTube'][i]
            for i in range(len(comparison_data['Metric']))
        ]
        
        df_comparison = pd.DataFrame(comparison_data)
        
        # Save as CSV
        comparison_file = os.path.join(output_dir, 'platform_comparison_table.csv')
        df_comparison.to_csv(comparison_file, index=False, encoding='utf-8-sig')
        print(f"   ✅ Comparison table: {comparison_file}")
        
        # Save as JSON
        json_file = os.path.join(output_dir, 'platform_comparison_results.json')
        results = {
            'comparison_date': datetime.now().isoformat(),
            'twitter_dataset_size': len(self.twitter_df),
            'youtube_dataset_size': len(self.youtube_df),
            'comparison_table': df_comparison.to_dict(orient='records'),
            'key_findings': self._generate_key_findings()
        }
        
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2)
        print(f"   ✅ Comparison JSON: {json_file}")
        
        # Print summary table
        print("\n" + "="*80)
        print("📊 PLATFORM COMPARISON TABLE")
        print("="*80)
        print(df_comparison.to_string(index=False))
        print("="*80)
    
    def _generate_key_findings(self) -> list:
        """Generate key findings from comparison."""
        findings = []
        
        # Sentiment finding
        twitter_pos_pct = (self.twitter_df['sentiment'] == 'positive').sum() / len(self.twitter_df) * 100
        youtube_pos_pct = (self.youtube_df['sentiment'] == 'positive').sum() / len(self.youtube_df) * 100
        
        if abs(twitter_pos_pct - youtube_pos_pct) > 10:
            platform = "Twitter" if twitter_pos_pct > youtube_pos_pct else "YouTube"
            diff = abs(twitter_pos_pct - youtube_pos_pct)
            findings.append(f"{platform} shows {diff:.1f}% more positive sentiment")
        
        # Critical awareness finding
        twitter_crit_pct = (self.twitter_df['is_critical'].sum() / len(self.twitter_df)) * 100
        youtube_crit_pct = (self.youtube_df['is_critical'].sum() / len(self.youtube_df)) * 100
        
        if abs(twitter_crit_pct - youtube_crit_pct) > 5:
            platform = "Twitter" if twitter_crit_pct > youtube_crit_pct else "YouTube"
            diff = abs(twitter_crit_pct - youtube_crit_pct)
            findings.append(f"{platform} demonstrates {diff:.1f}% higher critical awareness")
        
        # Dataset size finding
        if len(self.twitter_df) > 0 and len(self.youtube_df) > 0:
            ratio = max(len(self.twitter_df), len(self.youtube_df)) / min(len(self.twitter_df), len(self.youtube_df))
            if ratio > 2:
                larger = "Twitter" if len(self.twitter_df) > len(self.youtube_df) else "YouTube"
                findings.append(f"{larger} dataset is {ratio:.1f}x larger, indicating higher platform engagement")
        
        return findings


def main():
    """Main execution function."""
    print("🔄 Platform Comparison Tool - VIBE Project")
    print("=" * 60)
    
    # File paths
    twitter_file = 'twitter_analyzed_with_sentiment.csv'
    youtube_file = 'besharam_rang_2022_analyzed.csv'  # Adjust if different
    
    # Check files exist
    if not os.path.exists(twitter_file):
        print(f"\n❌ Twitter data not found: {twitter_file}")
        print("📝 Run analyze_twitter_sentiment.py first")
        return
    
    if not os.path.exists(youtube_file):
        print(f"\n⚠️  YouTube data not found: {youtube_file}")
        print("📝 This script requires both datasets for comparison")
        print("   Adjust the youtube_file path if your file has a different name")
        return
    
    # Perform comparison
    comparator = PlatformComparator(twitter_file, youtube_file)
    comparator.load_data()
    comparator.compare_sentiment_distribution()
    comparator.compare_critical_awareness()
    comparator.create_comparison_charts()
    comparator.generate_comparison_report()
    
    print("\n" + "="*60)
    print("✅ Platform Comparison Complete!")
    print("="*60)
    print("\n📊 Generated files:")
    print("   - platform_sentiment_comparison.png")
    print("   - platform_critical_awareness_comparison.png")
    print("   - platform_comparison_dashboard.png")
    print("   - platform_comparison_table.csv")
    print("   - platform_comparison_results.json")


if __name__ == "__main__":
    main()
