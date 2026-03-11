"""
Confused.com A/B Test Analysis - Python Implementation
Simple, standalone script - just run: python analyze.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm
from datetime import datetime

print("="*70)
print("CONFUSED.COM A/B TEST ANALYSIS")
print("="*70)
print(f"\nStarting analysis at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# ============================================================================
# 1. LOAD DATA
# ============================================================================
print("1. Loading data...")

df = pd.read_csv('../data/ab_test_results.csv', index_col=0)
df['date'] = pd.to_datetime(df['date'])

print(f"   ✓ Loaded {len(df):,} records")
print(f"   ✓ Date range: {df['date'].min().date()} to {df['date'].max().date()}")

# ============================================================================
# 2. DATA QUALITY CHECK
# ============================================================================
print("\n2. Data quality check...")

print(f"   Missing values: {df.isnull().sum().sum()}")
print(f"   Columns: {', '.join(df.columns)}")

# ============================================================================
# 3. OVERALL METRICS
# ============================================================================
print("\n3. Overall performance...")

overall_visits = len(df)
overall_switches = df['switched'].sum()
overall_cr = df['switched'].mean()

print(f"   Total visits: {overall_visits:,}")
print(f"   Total switches: {overall_switches:,}")
print(f"   Overall conversion rate: {overall_cr:.4f} ({overall_cr*100:.2f}%)")

# ============================================================================
# 4. A/B TEST ANALYSIS
# ============================================================================
print("\n4. A/B Test analysis...")

# Filter test period (March 5-25, 2018)
test_start = pd.to_datetime('2018-03-05')
test_end = pd.to_datetime('2018-03-25')

df_test = df[(df['date'] >= test_start) & (df['date'] <= test_end)].copy()
print(f"   Test period: {test_start.date()} to {test_end.date()}")
print(f"   Test visits: {len(df_test):,}")

# Filter A and B variants
df_a = df_test[df_test['experimentBucket'] == 'A']
df_b = df_test[df_test['experimentBucket'] == 'B']

# Calculate metrics
n_a = len(df_a)
n_b = len(df_b)
x_a = df_a['switched'].sum()
x_b = df_b['switched'].sum()
p_a = x_a / n_a if n_a > 0 else 0
p_b = x_b / n_b if n_b > 0 else 0

print(f"\n   VARIANT A (Original):")
print(f"   - Visits: {n_a:,}")
print(f"   - Switches: {x_a:,}")
print(f"   - Conversion rate: {p_a:.4f} ({p_a*100:.2f}%)")

print(f"\n   VARIANT B (New Design):")
print(f"   - Visits: {n_b:,}")
print(f"   - Switches: {x_b:,}")
print(f"   - Conversion rate: {p_b:.4f} ({p_b*100:.2f}%)")

# Calculate lift
lift = ((p_b - p_a) / p_a * 100) if p_a > 0 else 0
print(f"\n   LIFT: {lift:+.2f}%")

# ============================================================================
# 5. STATISTICAL SIGNIFICANCE
# ============================================================================
print("\n5. Statistical significance testing...")

# Two-proportion z-test
p_pooled = (x_a + x_b) / (n_a + n_b)
se = np.sqrt(p_pooled * (1 - p_pooled) * (1/n_a + 1/n_b))
z_score = (p_b - p_a) / se
p_value = 2 * (1 - norm.cdf(abs(z_score)))

# Confidence interval
diff = p_b - p_a
se_diff = np.sqrt(p_a * (1 - p_a) / n_a + p_b * (1 - p_b) / n_b)
ci_lower = diff - 1.96 * se_diff
ci_upper = diff + 1.96 * se_diff

print(f"   Z-score: {z_score:.4f}")
print(f"   P-value: {p_value:.4f}")
print(f"   95% CI: [{ci_lower*100:.2f}%, {ci_upper*100:.2f}%]")

if p_value < 0.05:
    print(f"   ✓ STATISTICALLY SIGNIFICANT (p < 0.05)")
    conclusion = "SIGNIFICANT"
else:
    print(f"   ✗ NOT statistically significant (p >= 0.05)")
    conclusion = "NOT SIGNIFICANT"

# ============================================================================
# 6. SEGMENTATION: DEVICE TYPE
# ============================================================================
print("\n6. Segmentation by device type...")

for device in df_test['deviceType'].unique():
    df_device = df_test[df_test['deviceType'] == device]
    df_device_a = df_device[df_device['experimentBucket'] == 'A']
    df_device_b = df_device[df_device['experimentBucket'] == 'B']
    
    if len(df_device_a) > 0 and len(df_device_b) > 0:
        cr_a = df_device_a['switched'].mean()
        cr_b = df_device_b['switched'].mean()
        device_lift = ((cr_b - cr_a) / cr_a * 100) if cr_a > 0 else 0
        
        print(f"   {device}:")
        print(f"     A: {cr_a*100:.2f}% | B: {cr_b*100:.2f}% | Lift: {device_lift:+.2f}%")

# ============================================================================
# 7. SEGMENTATION: CHANNEL
# ============================================================================
print("\n7. Segmentation by channel...")

for channel in df_test['channel'].unique():
    df_channel = df_test[df_test['channel'] == channel]
    df_channel_a = df_channel[df_channel['experimentBucket'] == 'A']
    df_channel_b = df_channel[df_channel['experimentBucket'] == 'B']
    
    if len(df_channel_a) > 0 and len(df_channel_b) > 0:
        cr_a = df_channel_a['switched'].mean()
        cr_b = df_channel_b['switched'].mean()
        channel_lift = ((cr_b - cr_a) / cr_a * 100) if cr_a > 0 else 0
        
        print(f"   {channel}:")
        print(f"     A: {cr_a*100:.2f}% | B: {cr_b*100:.2f}% | Lift: {channel_lift:+.2f}%")

# ============================================================================
# 8. VISUALIZATION
# ============================================================================
print("\n8. Creating visualizations...")

# Create figure
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Plot 1: Conversion rates
variants = ['A (Original)', 'B (New Design)']
conv_rates = [p_a * 100, p_b * 100]
colors = ['#3498db', '#e74c3c']

bars = axes[0].bar(variants, conv_rates, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
axes[0].set_ylabel('Conversion Rate (%)', fontweight='bold', fontsize=12)
axes[0].set_title('A/B Test: Conversion Rate Comparison', fontweight='bold', fontsize=14)
axes[0].set_ylim([0, max(conv_rates) * 1.3])

for bar, val in zip(bars, conv_rates):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, 
                f'{val:.2f}%', ha='center', fontweight='bold', fontsize=12)

# Plot 2: Sample sizes
visits = [n_a, n_b]
bars2 = axes[1].bar(variants, visits, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
axes[1].set_ylabel('Number of Visits', fontweight='bold', fontsize=12)
axes[1].set_title('Sample Size by Variant', fontweight='bold', fontsize=14)

for bar, val in zip(bars2, visits):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200, 
                f'{val:,}', ha='center', fontweight='bold', fontsize=12)

plt.tight_layout()
plt.savefig('../results/ab_test_results.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: ../results/ab_test_results.png")

# ============================================================================
# 9. EXPORT RESULTS
# ============================================================================
print("\n9. Exporting results...")

# Create summary
summary = pd.DataFrame([{
    'Metric': 'Variant A Conversion Rate',
    'Value': f'{p_a*100:.2f}%'
}, {
    'Metric': 'Variant B Conversion Rate', 
    'Value': f'{p_b*100:.2f}%'
}, {
    'Metric': 'Lift',
    'Value': f'{lift:+.2f}%'
}, {
    'Metric': 'P-value',
    'Value': f'{p_value:.4f}'
}, {
    'Metric': 'Statistical Significance',
    'Value': conclusion
}, {
    'Metric': 'Sample Size A',
    'Value': f'{n_a:,}'
}, {
    'Metric': 'Sample Size B',
    'Value': f'{n_b:,}'
}])

summary.to_csv('../results/summary.csv', index=False)
print(f"   ✓ Saved: ../results/summary.csv")

# ============================================================================
# 10. FINAL SUMMARY
# ============================================================================
print("\n" + "="*70)
print("FINAL SUMMARY")
print("="*70)
print(f"\nVariant A (Original):    {p_a*100:.2f}% conversion")
print(f"Variant B (New Design):  {p_b*100:.2f}% conversion")
print(f"Lift:                    {lift:+.2f}%")
print(f"P-value:                 {p_value:.4f}")
print(f"Result:                  {conclusion}")
print(f"\n95% Confidence Interval: [{ci_lower*100:.2f}%, {ci_upper*100:.2f}%]")
print(f"Sample Sizes:            A={n_a:,} | B={n_b:,}")

print("\n" + "="*70)
print("ANALYSIS COMPLETE!")
print("="*70)
print(f"\nCompleted at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"\nResults saved to: ../results/")
print(f"  - ab_test_results.png")
print(f"  - summary.csv")
