import pandas as pd
import numpy as np

def calculate_kpis(df):
    """Calculate key performance indicators for the trading dataset."""
    kpis = {}
    
    total_trades = len(df)
    kpis['total_trades'] = total_trades
    
    if total_trades == 0:
        return kpis
        
    kpis['average_profit'] = df['closed_pnl'].mean()
    kpis['median_profit'] = df['closed_pnl'].median()
    
    # Win / Loss rates
    wins = df[df['closed_pnl'] > 0]
    losses = df[df['closed_pnl'] < 0]
    
    kpis['win_rate'] = len(wins) / total_trades if total_trades > 0 else 0
    kpis['loss_rate'] = len(losses) / total_trades if total_trades > 0 else 0
    
    kpis['average_leverage'] = df['leverage'].mean()
    kpis['average_trade_size'] = df['trade_size'].mean()
    
    kpis['highest_profit'] = df['closed_pnl'].max()
    kpis['lowest_profit'] = df['closed_pnl'].min()
    
    # Sentiment group profits
    kpis['fear_trading_profit'] = df[df['sentiment_group'] == 'Fear']['closed_pnl'].sum()
    kpis['greed_trading_profit'] = df[df['sentiment_group'] == 'Greed']['closed_pnl'].sum()
    kpis['neutral_trading_profit'] = df[df['sentiment_group'] == 'Neutral']['closed_pnl'].sum()
    
    return kpis

def analyze_by_sentiment(df):
    """Aggregate trading metrics grouped by sentiment category."""
    # Group by sentiment_group
    grouped = df.groupby('sentiment_group').agg(
        avg_pnl=('closed_pnl', 'mean'),
        sum_pnl=('closed_pnl', 'sum'),
        avg_leverage=('leverage', 'mean'),
        avg_trade_size=('trade_size', 'mean'),
        trade_count=('closed_pnl', 'count')
    ).reset_index()
    
    # Calculate Buy/Sell ratios by sentiment group
    ratio_list = []
    for group in df['sentiment_group'].unique():
        sub_df = df[df['sentiment_group'] == group]
        buys = len(sub_df[sub_df['side'].str.lower() == 'buy'])
        sells = len(sub_df[sub_df['side'].str.lower() == 'sell'])
        ratio = buys / sells if sells > 0 else np.nan
        ratio_list.append({'sentiment_group': group, 'buy_sell_ratio': ratio})
        
    ratio_df = pd.DataFrame(ratio_list)
    result = pd.merge(grouped, ratio_df, on='sentiment_group')
    return result

def get_summary_statistics(df):
    """Get general statistical overview of numerical columns."""
    cols = ['closed_pnl', 'leverage', 'trade_size', 'fng_value']
    existing_cols = [c for c in cols if c in df.columns]
    return df[existing_cols].describe().transpose()
