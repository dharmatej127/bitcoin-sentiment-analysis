import os
import pandas as pd
from src.utils import setup_directories, DATA_DIR, OUTPUTS_DIR
from src.data_loader import load_csv_data
from src.preprocessing import clean_fear_greed, clean_trader_data, merge_datasets
from src.feature_engineering import engineer_features
from src.trader_analysis import calculate_kpis, analyze_by_sentiment, get_summary_statistics
from src.visualization import generate_all_visualizations
from src.report_generator import generate_pdf_report

def main():
    print("="*60)
    print("Starting Bitcoin Market Sentiment vs Trader Performance Pipeline")
    print("="*60)
    
    # Step 1: Setup Directories
    setup_directories()
    
    # Paths for datasets
    fng_path = os.path.join(DATA_DIR, "fear_greed_index.csv")
    trader_path = os.path.join(DATA_DIR, "historical_data.csv")
    
    # Step 2: Load raw data
    fng_raw = load_csv_data(fng_path)
    trader_raw = load_csv_data(trader_path)
    
    # Step 3: Preprocess and clean datasets
    fng_cleaned = clean_fear_greed(fng_raw)
    trader_cleaned = clean_trader_data(trader_raw)
    
    # Save cleaned trader dataset as required
    cleaned_output_path = os.path.join(OUTPUTS_DIR, "cleaned_dataset.csv")
    trader_cleaned.to_csv(cleaned_output_path, index=False)
    print(f"Saved cleaned dataset: {cleaned_output_path}")
    
    # Step 4: Merge datasets
    merged_df = merge_datasets(trader_cleaned, fng_cleaned)
    
    # Step 5: Feature Engineering
    processed_df = engineer_features(merged_df)
    
    # Save merged dataset as required
    merged_output_path = os.path.join(OUTPUTS_DIR, "merged_dataset.csv")
    processed_df.to_csv(merged_output_path, index=False)
    print(f"Saved merged dataset: {merged_output_path}")
    
    # Step 6: Perform calculations and KPI computation
    kpis = calculate_kpis(processed_df)
    sentiment_summary = analyze_by_sentiment(processed_df)
    summary_stats = get_summary_statistics(processed_df)
    
    # Save summary statistics
    stats_output_path = os.path.join(OUTPUTS_DIR, "summary_statistics.csv")
    summary_stats.to_csv(stats_output_path)
    print(f"Saved summary statistics: {stats_output_path}")
    
    print("\nCalculated KPIs:")
    for k, v in kpis.items():
        if isinstance(v, float):
            print(f"  {k:.<30} {v:.4f}")
        else:
            print(f"  {k:.<30} {v}")
            
    # Step 7: Generate Visualizations
    generate_all_visualizations(processed_df)
    
    # Step 8: Compile PDF Report
    generate_pdf_report(kpis, sentiment_summary)
    
    print("="*60)
    print("Pipeline Execution Completed Successfully!")
    print("="*60)

if __name__ == "__main__":
    main()
