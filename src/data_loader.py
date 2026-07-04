import os
import pandas as pd

def load_csv_data(file_path):
    """Load a CSV file from a given path and return a pandas DataFrame."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Data file not found at: {file_path}")
    
    print(f"Loading data from {file_path}...")
    df = pd.read_csv(file_path)
    print(f"Successfully loaded {file_path}. Shape: {df.shape}")
    return df
