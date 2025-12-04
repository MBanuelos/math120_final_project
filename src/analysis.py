import pandas as pd
import matplotlib.pyplot as plt

def calculate_summary_stats(df, column):
    """Calculate basic summary statistics for a numeric column."""
    return {
        'mean': df[column].mean(),
        'median': df[column].median(),
        'std': df[column].std(),
        'min': df[column].min(),
        'max': df[column].max()
    }

def sales_by_category(df):
    """Calculate total sales by product category."""
    return df.groupby('category')['sales'].sum().sort_values(ascending=False)

def plot_sales_by_region(df):
    """Create a bar plot of sales by region."""
    region_sales = df.groupby('region')['sales'].sum()
    plt.figure(figsize=(8, 6))
    region_sales.plot(kind='bar')
    plt.title('Total Sales by Region')
    plt.ylabel('Sales ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    return plt