import pandas as pd
import numpy as np

def clean_fear_greed(df):
    """Clean and validate the Fear & Greed Index dataset."""
    df = df.copy()
    
    # 1. Standardize column names (lowercase, strip whitespace)
    df.columns = [col.strip().lower() for col in df.columns]
    
    # Rename columns if needed to match expected
    # Expected columns: date, fng_value, sentiment
    
    # 2. Remove duplicates
    initial_rows = len(df)
    df = df.drop_duplicates()
    print(f"Fear & Greed: Removed {initial_rows - len(df)} duplicate rows.")
    
    # 3. Convert timestamps to datetime and normalize to date
    df['date'] = pd.to_datetime(df['date'])
    
    # 4. Handle missing values
    # For numeric values, we can interpolate or drop. Let's interpolate fng_value
    if 'fng_value' in df.columns:
        df['fng_value'] = pd.to_numeric(df['fng_value'], errors='coerce')
        df['fng_value'] = df['fng_value'].interpolate(method='linear').ffill().bfill()
        df['fng_value'] = df['fng_value'].round().astype(int)
        
    # For categorical sentiment, fill using F&G values mapping
    if 'sentiment' in df.columns:
        df['sentiment'] = df['sentiment'].fillna(
            df['fng_value'].apply(lambda x: 
                "Extreme Fear" if x <= 25 else 
                ("Fear" if x <= 45 else 
                 ("Neutral" if x <= 55 else 
                  ("Greed" if x <= 75 else "Extreme Greed")))
            )
        )
        
    return df

def clean_trader_data(df):
    """Clean and validate the Hyperliquid Historical Trader dataset."""
    df = df.copy()
    
    # 1. Standardize column names to snake_case
    df.rename(columns={
        "Timestamp": "timestamp",
        "TraderAddress": "trader_address",
        "ClosedPnL": "closed_pnl",
        "Leverage": "leverage",
        "TradeSize": "trade_size",
        "Side": "side"
    }, inplace=True)
    
    # 2. Remove duplicates
    initial_rows = len(df)
    df = df.drop_duplicates()
    print(f"Trader Data: Removed {initial_rows - len(df)} duplicate rows.")
    
    # 3. Convert timestamp to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    # Extract date for merging
    df['date'] = df['timestamp'].dt.normalize()
    
    # 4. Validate and coerce numeric columns
    numeric_cols = ['closed_pnl', 'leverage', 'trade_size']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
    # 5. Handle missing values
    # Fill ClosedPnL missing with 0.0
    df['closed_pnl'] = df['closed_pnl'].fillna(0.0)
    # Fill Leverage with median (since it's integer leverage usually)
    df['leverage'] = df['leverage'].fillna(df['leverage'].median())
    # Fill TradeSize with median
    df['trade_size'] = df['trade_size'].fillna(df['trade_size'].median())
    # Fill Side with most frequent
    df['side'] = df['side'].fillna(df['side'].mode()[0] if not df['side'].empty else "Buy")
    
    return df

def merge_datasets(trader_df, fng_df):
    """Merge trader logs and daily Fear & Greed index using the date."""
    print("Merging datasets on daily Date...")
    # Ensure fng_df has date as datetime
    fng_df = fng_df.copy()
    fng_df['date'] = pd.to_datetime(fng_df['date'])
    
    # Merge
    merged_df = pd.merge(trader_df, fng_df, on='date', how='inner')
    print(f"Merge complete. Merged shape: {merged_df.shape}")
    return merged_df
