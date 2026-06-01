"""
Sales Trend Visualization - Main Analysis Script
Comprehensive retail sales analytics with KPIs, visualizations, and business insights
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for professional visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Load data
print("=" * 80)
print("SALES TREND VISUALIZATION - RETAIL ANALYTICS DASHBOARD")
print("=" * 80)
print("\nLoading dataset...")
df = pd.read_csv('data/retail_sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
df['Quarter'] = df['Date'].dt.quarter
df['Month_Name'] = df['Date'].dt.month_name()
print(f"[OK] Dataset loaded: {len(df)} records")
print(f"[OK] Date range: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")

# ============================================================================
# SECTION 1: KPI SUMMARY DASHBOARD
# ============================================================================
print("\n" + "=" * 80)
print("SECTION 1: KPI SUMMARY DASHBOARD")
print("=" * 80)

total_revenue = df['Revenue'].sum()
total_orders = len(df)
avg_order_value = df['Revenue'].mean()
total_profit = df['Profit'].sum()
profit_margin = (total_profit / total_revenue) * 100

# Best performing region
region_revenue = df.groupby('Region')['Revenue'].sum().sort_values(ascending=False)
best_region = region_revenue.index[0]
best_region_revenue = region_revenue.iloc[0]

print(f"\n[CHART] KEY PERFORMANCE INDICATORS (KPIs)")
print("-" * 80)
print(f"Total Revenue:           ${total_revenue:,.2f}")
print(f"Total Orders:            {total_orders:,}")
print(f"Average Order Value:     ${avg_order_value:,.2f}")
print(f"Total Profit:            ${total_profit:,.2f}")
print(f"Profit Margin:           {profit_margin:.2f}%")
print(f"Best Performing Region:  {best_region} (${best_region_revenue:,.2f})")

# ============================================================================
# SECTION 2: ADVANCED BUSINESS ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("SECTION 2: ADVANCED BUSINESS ANALYSIS")
print("=" * 80)

# Revenue by Region
print("\n[REGION] REVENUE BY REGION")
print("-" * 80)
for region, revenue in region_revenue.items():
    percentage = (revenue / total_revenue) * 100
    print(f"{region:12s}: ${revenue:,.2f} ({percentage:.1f}%)")

# Revenue by Product Category
category_revenue = df.groupby('Product_Category')['Revenue'].sum().sort_values(ascending=False)
print("\n[CATEGORY] REVENUE BY PRODUCT CATEGORY")
print("-" * 80)
for category, revenue in category_revenue.items():
    percentage = (revenue / total_revenue) * 100
    print(f"{category:20s}: ${revenue:,.2f} ({percentage:.1f}%)")

# Monthly Sales Growth Rate
monthly_revenue = df.groupby(['Month', 'Month_Name'])['Revenue'].sum().reset_index()
monthly_revenue['Growth_Rate'] = monthly_revenue['Revenue'].pct_change() * 100
print("\n[GROWTH] MONTHLY SALES GROWTH RATE")
print("-" * 80)
for _, row in monthly_revenue.iterrows():
    growth = row['Growth_Rate']
    growth_str = f"{growth:+.1f}%" if pd.notna(growth) else "N/A"
    print(f"{row['Month_Name']:12s}: ${row['Revenue']:,.2f} ({growth_str})")

# Quarterly Performance
quarterly_revenue = df.groupby('Quarter')['Revenue'].sum()
quarterly_profit = df.groupby('Quarter')['Profit'].sum()
print("\n[QUARTERLY] QUARTERLY PERFORMANCE")
print("-" * 80)
for quarter in sorted(quarterly_revenue.index):
    revenue = quarterly_revenue[quarter]
    profit = quarterly_profit[quarter]
    margin = (profit / revenue) * 100
    print(f"Q{quarter}: Revenue ${revenue:,.2f} | Profit ${profit:,.2f} | Margin {margin:.1f}%")

# Top 10 Products
product_revenue = df.groupby('Product_Name')['Revenue'].sum().sort_values(ascending=False).head(10)
print("\n[TOP PRODUCTS] TOP 10 PRODUCTS BY REVENUE")
print("-" * 80)
for idx, (product, revenue) in enumerate(product_revenue.items(), 1):
    print(f"{idx:2d}. {product:25s}: ${revenue:,.2f}")

# Profitability Analysis
category_profit = df.groupby('Product_Category')['Profit'].sum()
category_margin = (category_profit / category_revenue) * 100
print("\n[PROFIT] PROFITABILITY ANALYSIS BY CATEGORY")
print("-" * 80)
for category in category_revenue.index:
    revenue = category_revenue[category]
    profit = category_profit[category]
    margin = category_margin[category]
    print(f"{category:20s}: Revenue ${revenue:,.2f} | Profit ${profit:,.2f} | Margin {margin:.1f}%")

# Seasonal Sales Trends
seasonal_data = df.groupby('Month_Name')['Revenue'].sum()
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
               'July', 'August', 'September', 'October', 'November', 'December']
seasonal_data = seasonal_data.reindex(month_order)
print("\n[SEASONAL] SEASONAL SALES TRENDS")
print("-" * 80)
for month, revenue in seasonal_data.items():
    print(f"{month:12s}: ${revenue:,.2f}")

# ============================================================================
# SECTION 3: VISUALIZATIONS
# ============================================================================
print("\n" + "=" * 80)
print("SECTION 3: GENERATING VISUALIZATIONS")
print("=" * 80)

# Create outputs directory if it doesn't exist
import os
os.makedirs('outputs', exist_ok=True)

# 1. Revenue Trend Line Chart
print("\n[VISUALIZATION] Creating Revenue Trend Line Chart...")
fig, ax = plt.subplots(figsize=(14, 6))
daily_revenue = df.groupby('Date')['Revenue'].sum().rolling(window=7).mean()
ax.plot(daily_revenue.index, daily_revenue.values, linewidth=2, color='#2E86AB')
ax.fill_between(daily_revenue.index, daily_revenue.values, alpha=0.3, color='#2E86AB')
ax.set_title('Revenue Trend (7-Day Moving Average)', fontsize=16, fontweight='bold')
ax.set_xlabel('Date', fontsize=12)
ax.set_ylabel('Revenue ($)', fontsize=12)
ax.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('outputs/01_revenue_trend.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: outputs/01_revenue_trend.png")

# 2. Regional Comparison Bar Chart
print("[VISUALIZATION] Creating Regional Comparison Bar Chart...")
fig, ax = plt.subplots(figsize=(12, 6))
colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#3B1F2B']
bars = ax.bar(region_revenue.index, region_revenue.values, color=colors, edgecolor='black', linewidth=1.5)
ax.set_title('Revenue by Region', fontsize=16, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Revenue ($)', fontsize=12)
ax.grid(True, alpha=0.3, axis='y')
# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'${height/1000:.1f}K',
            ha='center', va='bottom', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/02_regional_comparison.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: outputs/02_regional_comparison.png")

# 3. Pie Chart for Categories
print("[VISUALIZATION] Creating Category Pie Chart...")
fig, ax = plt.subplots(figsize=(12, 8))
sizes = category_revenue.values
colors_pie = plt.cm.Set3(np.linspace(0, 1, len(sizes)))
wedges, texts, autotexts = ax.pie(sizes, labels=category_revenue.index, autopct='%1.1f%%',
                                     colors=colors_pie, startangle=90, 
                                     textprops={'fontsize': 11, 'fontweight': 'bold'})
ax.set_title('Revenue Distribution by Product Category', fontsize=16, fontweight='bold')
# Add total revenue annotation
total_rev = sum(sizes)
ax.text(0.5, 1.02, f'Total Revenue: ${total_rev:,.0f}', 
        transform=ax.transAxes, ha='center', fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/03_category_pie.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: outputs/03_category_pie.png")

# 4. Heatmap
print("[VISUALIZATION] Creating Monthly-Regional Heatmap...")
pivot_data = df.pivot_table(values='Revenue', index='Month_Name', columns='Region', aggfunc='sum')
month_order_heatmap = ['January', 'February', 'March', 'April', 'May', 'June', 
                       'July', 'August', 'September', 'October', 'November', 'December']
pivot_data = pivot_data.reindex(month_order_heatmap)
fig, ax = plt.subplots(figsize=(12, 8))
sns.heatmap(pivot_data, annot=True, fmt='.0f', cmap='YlOrRd', cbar_kws={'label': 'Revenue ($)'}, 
            linewidths=0.5, ax=ax)
ax.set_title('Monthly Revenue Heatmap by Region', fontsize=16, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Month', fontsize=12)
plt.tight_layout()
plt.savefig('outputs/04_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: outputs/04_heatmap.png")

# 5. Profit vs Revenue Scatter Plot
print("[VISUALIZATION] Creating Profit vs Revenue Scatter Plot...")
fig, ax = plt.subplots(figsize=(12, 8))
scatter = ax.scatter(df['Revenue'], df['Profit'], alpha=0.6, c=df['Revenue'], 
                    cmap='viridis', s=50, edgecolors='black', linewidth=0.5)
ax.set_title('Profit vs Revenue Analysis', fontsize=16, fontweight='bold')
ax.set_xlabel('Revenue ($)', fontsize=12)
ax.set_ylabel('Profit ($)', fontsize=12)
ax.grid(True, alpha=0.3)
plt.colorbar(scatter, label='Revenue ($)')
# Add trend line
z = np.polyfit(df['Revenue'], df['Profit'], 1)
p = np.poly1d(z)
ax.plot(df['Revenue'], p(df['Revenue']), "r--", alpha=0.8, linewidth=2, label='Trend Line')
ax.legend()
plt.tight_layout()
plt.savefig('outputs/05_profit_revenue_scatter.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: outputs/05_profit_revenue_scatter.png")

# 6. Top Products Chart
print("[VISUALIZATION] Creating Top Products Chart...")
fig, ax = plt.subplots(figsize=(14, 8))
bars = ax.barh(range(len(product_revenue)), product_revenue.values, color='#2E86AB', edgecolor='black', linewidth=1)
ax.set_yticks(range(len(product_revenue)))
ax.set_yticklabels(product_revenue.index, fontsize=11)
ax.set_xlabel('Revenue ($)', fontsize=12)
ax.set_title('Top 10 Products by Revenue', fontsize=16, fontweight='bold')
ax.grid(True, alpha=0.3, axis='x')
# Add value labels
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2,
            f'${width:,.0f}',
            ha='left', va='center', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/06_top_products.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: outputs/06_top_products.png")

# 7. Quarterly Dashboard
print("[VISUALIZATION] Creating Quarterly Dashboard...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Quarterly Performance Dashboard', fontsize=18, fontweight='bold')

# Quarterly Revenue
axes[0, 0].bar(quarterly_revenue.index, quarterly_revenue.values, color='#2E86AB', edgecolor='black')
axes[0, 0].set_title('Quarterly Revenue', fontsize=14, fontweight='bold')
axes[0, 0].set_xlabel('Quarter')
axes[0, 0].set_ylabel('Revenue ($)')
axes[0, 0].grid(True, alpha=0.3, axis='y')

# Quarterly Profit
axes[0, 1].bar(quarterly_profit.index, quarterly_profit.values, color='#A23B72', edgecolor='black')
axes[0, 1].set_title('Quarterly Profit', fontsize=14, fontweight='bold')
axes[0, 1].set_xlabel('Quarter')
axes[0, 1].set_ylabel('Profit ($)')
axes[0, 1].grid(True, alpha=0.3, axis='y')

# Quarterly Orders
quarterly_orders = df.groupby('Quarter').size()
axes[1, 0].bar(quarterly_orders.index, quarterly_orders.values, color='#F18F01', edgecolor='black')
axes[1, 0].set_title('Quarterly Order Count', fontsize=14, fontweight='bold')
axes[1, 0].set_xlabel('Quarter')
axes[1, 0].set_ylabel('Number of Orders')
axes[1, 0].grid(True, alpha=0.3, axis='y')

# Quarterly Margin
quarterly_margin = (quarterly_profit / quarterly_revenue) * 100
axes[1, 1].bar(quarterly_margin.index, quarterly_margin.values, color='#C73E1D', edgecolor='black')
axes[1, 1].set_title('Quarterly Profit Margin', fontsize=14, fontweight='bold')
axes[1, 1].set_xlabel('Quarter')
axes[1, 1].set_ylabel('Margin (%)')
axes[1, 1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('outputs/07_quarterly_dashboard.png', dpi=300, bbox_inches='tight')
plt.close()
print("[OK] Saved: outputs/07_quarterly_dashboard.png")

print("\n[OK] All visualizations generated successfully!")

# ============================================================================
# SECTION 4: BUSINESS REPORT GENERATION
# ============================================================================
print("\n" + "=" * 80)
print("SECTION 4: GENERATING BUSINESS REPORT")
print("=" * 80)

report = f"""
{'=' * 80}
SALES TREND VISUALIZATION - EXECUTIVE BUSINESS REPORT
{'=' * 80}
Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Analysis Period: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}

{'=' * 80}
EXECUTIVE SUMMARY
{'=' * 80}

This report provides a comprehensive analysis of retail sales performance for the 
fiscal year 2024. The analysis reveals key insights into revenue trends, regional 
performance, product category dynamics, and profitability metrics that inform 
strategic decision-making.

Key Highlights:
• Total revenue achieved: ${total_revenue:,.2f}
• Total orders processed: {total_orders:,}
• Overall profit margin: {profit_margin:.2f}%
• Best performing region: {best_region}
• Top product category: {category_revenue.index[0]}

{'=' * 80}
BUSINESS KPIs
{'=' * 80}

FINANCIAL METRICS:
  Total Revenue:           ${total_revenue:,.2f}
  Total Profit:            ${total_profit:,.2f}
  Profit Margin:           {profit_margin:.2f}%
  Average Order Value:     ${avg_order_value:,.2f}

OPERATIONAL METRICS:
  Total Orders:            {total_orders:,}
  Orders per Day:          {total_orders/365:.1f}
  Regions Active:          {df['Region'].nunique()}
  Product Categories:      {df['Product_Category'].nunique()}
  Unique Products:         {df['Product_Name'].nunique()}

{'=' * 80}
PERFORMANCE INSIGHTS
{'=' * 80}

REGIONAL PERFORMANCE:
The {best_region} region emerged as the top performer with ${best_region_revenue:,.2f} in revenue,
representing {(best_region_revenue/total_revenue)*100:.1f}% of total sales. This indicates
strong market penetration and customer engagement in this territory.

PRODUCT CATEGORY ANALYSIS:
{category_revenue.index[0]} leads all categories with ${category_revenue.iloc[0]:,.2f} in revenue,
followed by {category_revenue.index[1]} at ${category_revenue.iloc[1]:,.2f}. The diverse
product portfolio across {df['Product_Category'].nunique()} categories demonstrates effective
category management and inventory strategy.

SEASONAL TRENDS:
Sales data reveals distinct seasonal patterns with peak performance observed in
{seasonal_data.idxmax()} (${seasonal_data.max():,.2f}). This seasonal variation
suggests opportunities for targeted marketing campaigns and inventory optimization.

PROFITABILITY INSIGHTS:
The overall profit margin of {profit_margin:.2f}% indicates healthy operational efficiency.
{category_margin.idxmax()} category demonstrates the highest profitability at
{category_margin.max():.1f}% margin, suggesting premium pricing power or cost advantages.

GROWTH ANALYSIS:
Monthly growth rates show {'positive' if monthly_revenue['Growth_Rate'].mean() > 0 else 'mixed'} trends throughout the year,
with the highest growth recorded in {monthly_revenue.loc[monthly_revenue['Growth_Rate'].idxmax(), 'Month_Name']}.
This indicates {'strong' if monthly_revenue['Growth_Rate'].mean() > 5 else 'moderate'} market momentum.

{'=' * 80}
RECOMMENDATIONS
{'=' * 80}

STRATEGIC INITIATIVES:
1. Expand market presence in the {best_region} region by replicating successful
   strategies to underperforming regions.
2. Increase inventory allocation for {category_revenue.index[0]} and {category_revenue.index[1]}
   categories during peak seasons.
3. Develop targeted promotions for {category_revenue.index[-1]} category to improve
   its market share and profitability.

OPERATIONAL IMPROVEMENTS:
1. Implement dynamic pricing strategies based on seasonal demand patterns.
2. Enhance cross-selling opportunities by bundling high-margin products.
3. Optimize supply chain for top-performing products to reduce stockouts.

MARKETING INITIATIVES:
1. Launch regional marketing campaigns focusing on underperforming territories.
2. Develop category-specific promotional calendars aligned with seasonal trends.
3. Leverage data-driven customer segmentation for personalized marketing.

{'=' * 80}
FUTURE IMPROVEMENTS
{'=' * 80}

DATA ENHANCEMENTS:
• Incorporate customer demographic data for deeper segmentation analysis
• Add competitor pricing data for market positioning insights
• Integrate inventory levels for supply chain optimization

ANALYTICAL EXPANSION:
• Implement predictive modeling for demand forecasting
• Develop customer lifetime value analysis
• Create real-time dashboard for operational monitoring

TECHNICAL ENHANCEMENTS:
• Automate data pipeline for daily report generation
• Implement machine learning for anomaly detection
• Develop interactive dashboard with drill-down capabilities

{'=' * 80}
END OF REPORT
{'=' * 80}
"""

# Save report to file
with open('outputs/business_report.txt', 'w') as f:
    f.write(report)
print("[OK] Business report saved: outputs/business_report.txt")

# Print report to console
print(report)

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE!")
print("=" * 80)
print(f"\n[OUTPUTS] All outputs saved to 'outputs/' directory:")
print("   • 01_revenue_trend.png")
print("   • 02_regional_comparison.png")
print("   • 03_category_pie.png")
print("   • 04_heatmap.png")
print("   • 05_profit_revenue_scatter.png")
print("   • 06_top_products.png")
print("   • 07_quarterly_dashboard.png")
print("   • business_report.txt")
print("\n[OK] Project ready for internship submission!")
