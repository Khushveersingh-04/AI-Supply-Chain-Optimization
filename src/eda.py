import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_eda(filepath="../data/synthetic_sales_data.csv", output_dir="../outputs"):
    os.makedirs(output_dir, exist_ok=True)
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    
    print("Generating EDA visualizations...")
    
    # 1. Overall Sales Trend
    plt.figure(figsize=(12, 6))
    daily_sales = df.groupby('date')['sales_quantity'].sum().reset_index()
    sns.lineplot(data=daily_sales, x='date', y='sales_quantity')
    plt.title('Overall Daily Sales Trend')
    plt.xlabel('Date')
    plt.ylabel('Total Sales Quantity')
    plt.savefig(os.path.join(output_dir, 'overall_sales_trend.png'))
    plt.close()
    
    # 2. Sales by Category
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='category', y='sales_quantity')
    plt.title('Sales Distribution by Category')
    plt.savefig(os.path.join(output_dir, 'sales_by_category.png'))
    plt.close()
    
    # 3. Correlation Heatmap
    plt.figure(figsize=(10, 8))
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Feature Correlation Heatmap')
    plt.savefig(os.path.join(output_dir, 'correlation_heatmap.png'))
    plt.close()
    
    print(f"EDA complete. Plots saved to '{output_dir}'.")

if __name__ == "__main__":
    run_eda(filepath="data/synthetic_sales_data.csv", output_dir="outputs")
