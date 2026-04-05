import pandas as pd
import numpy as np
import os

def load_and_preprocess(filepath="../data/synthetic_sales_data.csv", output_dir="../data"):
    print(f"Loading data from {filepath}...")
    df = pd.read_csv(filepath)
    
    # Convert date to datetime
    df['date'] = pd.to_datetime(df['date'])
    
    # Sort values to ensure chronological order for lag features
    df = df.sort_values(by=['product_id', 'date']).reset_index(drop=True)
    
    # Extract time-based features (some may already exist from generator, but we ensure they are present)
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day
    df['dayofweek'] = df['date'].dt.dayofweek
    df['is_weekend'] = df['dayofweek'].apply(lambda x: 1 if x >= 5 else 0)
    
    print("Creating lag features and rolling averages...")
    
    # Create Lag Features (t-1, t-7, t-30) per product
    df['lag_1'] = df.groupby('product_id')['sales_quantity'].shift(1)
    df['lag_7'] = df.groupby('product_id')['sales_quantity'].shift(7)
    df['lag_30'] = df.groupby('product_id')['sales_quantity'].shift(30)
    
    # Create Rolling Averages per product
    df['rolling_avg_7'] = df.groupby('product_id')['sales_quantity'].transform(
        lambda x: x.shift(1).rolling(window=7, min_periods=1).mean()
    )
    df['rolling_avg_30'] = df.groupby('product_id')['sales_quantity'].transform(
        lambda x: x.shift(1).rolling(window=30, min_periods=1).mean()
    )
    
    # Drop rows with NaN values created by lag (optional, but good for ML)
    # We will fill NaNs for the rolling avg, but drop for 30-day lag if we want a clean dataset.
    # To save data early on, we can fill with the median or 0.
    df.bfill(inplace=True)
    df.fillna(0, inplace=True)  # Any remaining NaNs
    
    # Encoding categorical variables (Target Encoding or One-Hot)
    # Since category has a few unique values, we use One-Hot
    df = pd.get_dummies(df, columns=['category'], drop_first=True)
    
    # Save the processed data
    os.makedirs(output_dir, exist_ok=True)
    processed_path = os.path.join(output_dir, 'processed_data.csv')
    df.to_csv(processed_path, index=False)
    
    print(f"Preprocessing completed. Saved to {processed_path}")
    print(f"New Shape: {df.shape}")
    return df

if __name__ == "__main__":
    load_and_preprocess(filepath="data/synthetic_sales_data.csv", output_dir="data")
