import pandas as pd
import os

def load_raw_data(file_path):
    """Load raw data from CSV file."""
    return pd.read_csv(file_path)

def clean_sales_data(df):
    """Clean sales data by converting date column and handling missing values."""
    df['date'] = pd.to_datetime(df['date'])
    df['sales'] = pd.to_numeric(df['sales'], errors='coerce')
    return df.dropna()

def merge_data(sales_df, customer_df):
    """Merge sales data with customer information."""
    return pd.merge(sales_df, customer_df, on='customer_id', how='left')

def save_cleaned_data(df, output_path):
    """Save cleaned data to CSV file."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)