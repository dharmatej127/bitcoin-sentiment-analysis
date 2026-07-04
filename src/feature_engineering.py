import pandas as pd
import numpy as np

def engineer_features(df):
    """Engineer features for trader performance analysis."""
    df = df.copy()
    
    # 1. Define Win/Loss based on ClosedPnL
    df['is_win'] = df['closed_pnl'] > 0
    df['trade_outcome'] = np.where(df['closed_pnl'] > 0, "Win", "Loss")
    
    # 2. Daily trading volume (trade size)
    # Trade size is standard, let's also compute leverage-adjusted position size
    df['position_size'] = df['trade_size'] * df['leverage']
    
    # 3. Simple binary sentiment grouping: Fear vs Greed (Neutral excluded or categorized separately)
    # This simplifies comparing "under Fear" vs "under Greed"
    df['sentiment_group'] = np.where(
        df['sentiment'].isin(['Fear', 'Extreme Fear']), 'Fear',
        np.where(df['sentiment'].isin(['Greed', 'Extreme Greed']), 'Greed', 'Neutral')
    )
    
    # 4. Extract datetime components for trend analysis
    df['month'] = df['date'].dt.to_period('M')
    df['day_name'] = df['date'].dt.day_name()
    
    return df
