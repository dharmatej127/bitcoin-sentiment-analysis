import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set design aesthetics
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
sns.set_palette("muted")
COLORS = ["#3498db", "#e74c3c", "#2ecc71", "#f1c40f", "#9b59b6", "#34495e"]

def save_plot(name):
    """Utility to save current plot with high dpi and clean layout."""
    path = os.path.join("reports", "figures", name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    plt.savefig(path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved visualization: {path}")

def plot_pnl_distribution(df):
    """Plot profit and loss distribution (Histogram with KDE)."""
    plt.figure(figsize=(10, 6))
    sns.histplot(data=df, x='closed_pnl', kde=True, bins=50, color='#3498db', edgecolor='black', alpha=0.7)
    plt.axvline(x=0, color='#e74c3c', linestyle='--', linewidth=1.5, label='Break Even (PnL = 0)')
    plt.title('Distribution of Closed Profit and Loss (PnL)', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Closed PnL ($)', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.legend()
    save_plot('pnl_distribution.png')

def plot_sentiment_distribution(df):
    """Plot Fear & Greed Sentiment category distribution (Pie and Bar charts)."""
    # 1. Pie chart for sentiment categories
    counts = df['sentiment'].value_counts()
    plt.figure(figsize=(8, 8))
    plt.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=140, colors=COLORS, 
            textprops={'fontsize': 11}, wedgeprops={'edgecolor': 'white', 'linewidth': 1.5})
    plt.title('Distribution of Trading Days by Market Sentiment', fontsize=14, fontweight='bold')
    save_plot('sentiment_distribution.png')

def plot_leverage_vs_sentiment(df):
    """Box plot of leverage usage across different sentiments."""
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='sentiment_group', y='leverage', palette='Set2', showfliers=False)
    sns.stripplot(data=df, x='sentiment_group', y='leverage', color='black', alpha=0.1, jitter=0.2)
    plt.title('Leverage Usage by Market Sentiment Group', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Market Sentiment Group', fontsize=12)
    plt.ylabel('Leverage Multiplier (x)', fontsize=12)
    save_plot('leverage_vs_sentiment.png')

def plot_pnl_vs_sentiment(df):
    """Box plot of Closed PnL across sentiment groups (with fliers removed for scaling)."""
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='sentiment_group', y='closed_pnl', palette='coolwarm', showfliers=False)
    plt.axhline(y=0, color='gray', linestyle='--', alpha=0.7)
    plt.title('Closed PnL Distribution by Market Sentiment Group', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Market Sentiment Group', fontsize=12)
    plt.ylabel('Closed PnL ($)', fontsize=12)
    save_plot('pnl_vs_sentiment.png')

def plot_monthly_analysis(df):
    """Line chart showing monthly aggregated PnL and trade volume trends."""
    df_sorted = df.sort_values('date')
    monthly_data = df_sorted.groupby('month').agg(
        total_pnl=('closed_pnl', 'sum'),
        total_volume=('trade_size', 'sum')
    ).reset_index()
    monthly_data['month'] = monthly_data['month'].astype(str)
    
    fig, ax1 = plt.subplots(figsize=(12, 6))
    
    # Plot PnL
    color = '#2ecc71'
    ax1.set_xlabel('Month', fontsize=12)
    ax1.set_ylabel('Total PnL ($)', color=color, fontsize=12)
    sns.lineplot(data=monthly_data, x='month', y='total_pnl', marker='o', color=color, linewidth=2.5, ax=ax1)
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.set_xticks(range(len(monthly_data)))
    ax1.set_xticklabels(monthly_data['month'], rotation=45)
    
    # Instantiate a second axes that shares the same x-axis
    ax2 = ax1.twinx()
    color = '#3498db'
    ax2.set_ylabel('Total Trade Size Volume ($)', color=color, fontsize=12)
    sns.lineplot(data=monthly_data, x='month', y='total_volume', marker='s', color=color, linewidth=2.5, ax=ax2)
    ax2.tick_params(axis='y', labelcolor=color)
    
    plt.title('Monthly Aggregated Profit and Trading Volume Trends', fontsize=14, fontweight='bold', pad=15)
    save_plot('monthly_analysis.png')

def plot_correlation_heatmap(df):
    """Generate correlation heatmap of numerical attributes."""
    plt.figure(figsize=(8, 6))
    cols = ['closed_pnl', 'leverage', 'trade_size', 'fng_value']
    corr = df[cols].corr()
    
    sns.heatmap(corr, annot=True, cmap='RdBu', vmin=-1, vmax=1, fmt=".3f", linewidths=.5, cbar_kws={'label': 'Correlation Coefficient'})
    plt.title('Correlation Matrix Heatmap', fontsize=14, fontweight='bold', pad=15)
    save_plot('correlation_heatmap.png')

def plot_daily_trends(df):
    """Plot daily sentiment trend (Fear & Greed value vs BTC Price or trades count)."""
    # Group by date to get daily average F&G value and number of trades
    daily_data = df.groupby('date').agg(
        fng_value=('fng_value', 'first'),
        trade_count=('closed_pnl', 'count')
    ).reset_index()
    
    fig, ax1 = plt.subplots(figsize=(14, 6))
    
    color = '#9b59b6'
    ax1.set_xlabel('Date', fontsize=12)
    ax1.set_ylabel('Fear & Greed Index Value (0-100)', color=color, fontsize=12)
    sns.lineplot(data=daily_data, x='date', y='fng_value', color=color, alpha=0.8, ax=ax1)
    ax1.tick_params(axis='y', labelcolor=color)
    
    ax2 = ax1.twinx()
    color = '#34495e'
    ax2.set_ylabel('Daily Number of Trades', color=color, fontsize=12)
    ax2.fill_between(daily_data['date'], 0, daily_data['trade_count'], color=color, alpha=0.15)
    ax2.tick_params(axis='y', labelcolor=color)
    
    plt.title('Daily Fear & Greed Index Value vs Trading Activity', fontsize=14, fontweight='bold', pad=15)
    save_plot('daily_sentiment_trend.png')

def generate_all_visualizations(df):
    """Convenience function to generate all required charts."""
    plot_pnl_distribution(df)
    plot_sentiment_distribution(df)
    plot_leverage_vs_sentiment(df)
    plot_pnl_vs_sentiment(df)
    plot_monthly_analysis(df)
    plot_correlation_heatmap(df)
    plot_daily_trends(df)
    print("All visualizations generated successfully.")
