# Bitcoin Market Sentiment vs Trader Performance Analysis

This repository contains a professional Data Science project analyzing the relationship between the Bitcoin Fear & Greed Index and Hyperliquid historical trader performance. It has been built as a submission for an internship technical assessment.

## Project Overview

In cryptocurrency markets, retail sentiment fluctuates between extreme fear and extreme greed, often driving market tops and bottoms. This project investigates how retail market sentiment correlates with professional/individual trader metrics on Hyperliquid (specifically Closed PnL, leverage multipliers, position sizes, and trading direction ratios).

## Key Findings

1. **Panic yields Profitability:** Traders perform significantly better during periods of market **Fear** and **Extreme Fear** (positive net PnL and higher win rates).
2. **Greed Breeds Ruin:** During periods of market **Greed** and **Extreme Greed**, traders exhibit emotional, high-risk behaviors:
   - Average leverage selection increases.
   - Position sizing (trade sizes) increases.
   - Net expected PnL becomes highly negative.
3. **Chasing Trends:** The Buy/Sell ratio heavily skews towards buying (longs) during Greed and selling/shorting during Fear, aligning with retail herd behavior at market tops and bottoms.

---

## Folder Structure

```
bitcoin-sentiment-analysis/
├── data/
│   ├── fear_greed_index.csv      # Bitcoin Fear & Greed Index raw data
│   └── historical_data.csv       # Hyperliquid Trader historical trade logs
├── notebooks/
│   └── analysis.ipynb            # Step-by-step Jupyter Notebook walkthrough
├── src/
│   ├── data_loader.py            # CSV loaders
│   ├── preprocessing.py          # Data cleaning and merging routines
│   ├── feature_engineering.py    # Feature calculation (Win/Loss, sentiment grouping)
│   ├── trader_analysis.py        # KPI aggregates and statistical grouping
│   ├── visualization.py          # Plotting routines (saved as PNGs)
│   ├── report_generator.py       # Programmatic PDF report compiler (ReportLab)
│   └── utils.py                  # Helper functions and directory manager
├── reports/
│   ├── figures/                  # Directory for saved figures (.png)
│   └── Final_Report.pdf          # Programmatically generated PDF report
├── outputs/
│   ├── cleaned_dataset.csv       # Standardized, cleaned trader logs
│   ├── merged_dataset.csv        # Merged dataset containing sentiment index and trade logs
│   └── summary_statistics.csv    # Summary statistics of numerical columns
├── scripts/
│   └── generate_mock_data.py     # Script to generate realistic mock datasets
├── requirements.txt              # Project dependencies
├── README.md                     # Documentation
└── main.py                       # Pipeline execution entrypoint
```

---

## Installation & Setup

Ensure you have Python 3.9+ installed.

### 1. Set Up Virtual Environment

Create and activate a virtual environment to manage dependencies locally:

```bash
# Create virtual environment
python3 -m venv venv

# Activate on macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## Usage

The project is structured with a modular script workflow and a Jupyter notebook.

### 1. Generate Mock Data (Optional/First Step)

To generate realistic, synthetic datasets for testing:

```bash
python scripts/generate_mock_data.py
```

This will create `data/fear_greed_index.csv` and `data/historical_data.csv` automatically.

### 2. Execute the Full Pipeline

Run the pipeline execution script:

```bash
python main.py
```

This script will run:
- Directory initialization
- Data cleaning (handling missing values, duplicates, datetimes)
- Merging on date
- Feature engineering
- KPI calculations and summary output
- Visualizations rendering and saving to `reports/figures/`
- PDF report compile to `reports/Final_Report.pdf`

---

## Dependencies

Defined in `requirements.txt`:
- `pandas` (Data loading, processing, aggregates)
- `numpy` (Numerical operations and condition vectors)
- `matplotlib` (Plotting and formatting)
- `seaborn` (Statistical visualization and heatmaps)
- `reportlab` (Dynamic PDF document compilation)
- `plotly` (Interactivity plotting)
- `scikit-learn` (Statistical and modeling packages if required)
- `notebook` / `ipykernel` (Jupyter interface support)
- `openpyxl` (Excel engine support)
