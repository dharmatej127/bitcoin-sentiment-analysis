import os
import csv
import random
import math
from datetime import datetime, timedelta

def generate_data():
    print("Generating mock data...")
    # Create directories
    os.makedirs("data", exist_ok=True)
    
    # Generate Date range (1.5 years: Jan 1 2025 to June 30 2026)
    start_date = datetime(2025, 1, 1)
    end_date = datetime(2026, 6, 30)
    delta = end_date - start_date
    dates = [start_date + timedelta(days=i) for i in range(delta.days + 1)]
    n_days = len(dates)
    
    # 1. Generate Fear & Greed Index Data
    random.seed(42)
    fng_values = [50.0]
    for _ in range(n_days - 1):
        # Mean reversion towards 50, plus random walk component
        change = 0.05 * (50.0 - fng_values[-1]) + random.normalvariate(0, 5)
        val = max(10.0, min(95.0, fng_values[-1] + change))
        fng_values.append(val)
        
    fng_values = [int(round(v)) for v in fng_values]
    
    # Classify F&G
    sentiments = []
    for val in fng_values:
        if val <= 25:
            sentiments.append("Extreme Fear")
        elif val <= 45:
            sentiments.append("Fear")
        elif val <= 55:
            sentiments.append("Neutral")
        elif val <= 75:
            sentiments.append("Greed")
        else:
            sentiments.append("Extreme Greed")
            
    # Write fear_greed_index.csv (with a few duplicates and missing values manually injected)
    fng_file_path = "data/fear_greed_index.csv"
    with open(fng_file_path, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "fng_value", "sentiment"])
        for i in range(n_days):
            dt_str = dates[i].strftime("%Y-%m-%d")
            # Inject a missing value at index 15
            val = "" if i == 15 else fng_values[i]
            # Inject a missing sentiment at index 120
            sentiment = "" if i == 120 else sentiments[i]
            writer.writerow([dt_str, val, sentiment])
            
            # Inject duplicates at specific indices
            if i in [10, 50, 100]:
                writer.writerow([dt_str, val, sentiment])
                
    print(f"Saved {fng_file_path}")
    
    # 2. Generate Hyperliquid Historical Trader Data
    trader_ids = [f"0x{random.randint(100000, 999999):x}" for _ in range(50)]
    n_trades = 5000
    
    trade_dates = [random.choice(dates) for _ in range(n_trades)]
    trade_traders = [random.choice(trader_ids) for _ in range(n_trades)]
    
    date_to_fng = {dates[i].strftime("%Y-%m-%d"): fng_values[i] for i in range(n_days)}
    
    trader_file_path = "data/historical_data.csv"
    with open(trader_file_path, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "TraderAddress", "ClosedPnL", "Leverage", "TradeSize", "Side"])
        
        for i in range(n_trades):
            dt = trade_dates[i]
            dt_str = dt.strftime("%Y-%m-%d")
            # Generate random trade time
            hour = random.randint(0, 23)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            timestamp_str = f"{dt_str} {hour:02d}:{minute:02d}:{second:02d}"
            
            trader = trade_traders[i]
            fng = date_to_fng[dt_str]
            
            # Simulate trading behavior based on Fear & Greed index
            if fng >= 75:  # Extreme Greed
                lev = random.choice([10, 20, 50, 100])
                size = random.expovariate(1.0 / 50000) + 10000
                side = "Buy" if random.random() < 0.75 else "Sell"
                pnl = random.normalvariate(-1500, 8000)
            elif fng >= 56:  # Greed
                lev = random.choice([5, 10, 20, 50])
                size = random.expovariate(1.0 / 30000) + 5000
                side = "Buy" if random.random() < 0.65 else "Sell"
                pnl = random.normalvariate(-200, 4000)
            elif fng <= 25:  # Extreme Fear
                lev = random.choice([1, 2, 3, 5])
                size = random.expovariate(1.0 / 10000) + 1000
                side = "Buy" if random.random() < 0.30 else "Sell"
                pnl = random.normalvariate(1200, 2000)
            elif fng <= 45:  # Fear
                lev = random.choice([2, 5, 10])
                size = random.expovariate(1.0 / 15000) + 2000
                side = "Buy" if random.random() < 0.40 else "Sell"
                pnl = random.normalvariate(500, 3000)
            else:  # Neutral
                lev = random.choice([2, 5, 10, 20])
                size = random.expovariate(1.0 / 20000) + 3000
                side = "Buy" if random.random() < 0.50 else "Sell"
                pnl = random.normalvariate(100, 3500)
                
            pnl_val = f"{pnl:.2f}"
            lev_val = str(lev)
            size_val = f"{size:.2f}"
            
            # Inject a few missing values manually
            if i == 30:
                pnl_val = ""
            if i == 75:
                lev_val = ""
                
            writer.writerow([timestamp_str, trader, pnl_val, lev_val, size_val, side])
            
            # Inject duplicates at specific indices
            if i in [20, 100, 250]:
                writer.writerow([timestamp_str, trader, pnl_val, lev_val, size_val, side])
                
    print(f"Saved {trader_file_path}")

if __name__ == "__main__":
    generate_data()
