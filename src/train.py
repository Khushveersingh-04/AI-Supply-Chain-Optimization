import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
import os

def mean_absolute_percentage_error(y_true, y_pred):
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    # Avoid division by zero
    non_zero = y_true != 0
    if len(y_true[non_zero]) == 0:
        return 0.0
    return np.mean(np.abs((y_true[non_zero] - y_pred[non_zero]) / y_true[non_zero])) * 100

def train_and_evaluate(filepath="../data/processed_data.csv", output_dir="../models"):
    os.makedirs(output_dir, exist_ok=True)
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    
    # Sort chronologically
    df = df.sort_values('date')
    
    # Select features
    features = [c for c in df.columns if c not in ['date', 'product_id', 'sales_quantity']]
    target = 'sales_quantity'
    
    # Train-Test Split (last 30 days as test)
    test_start_date = df['date'].max() - pd.Timedelta(days=30)
    train_df = df[df['date'] < test_start_date]
    test_df = df[df['date'] >= test_start_date]
    
    X_train, y_train = train_df[features], train_df[target]
    X_test, y_test = test_df[features], test_df[target]
    
    print(f"Train samples: {len(X_train)}  Test samples: {len(X_test)}")
    
    models = {
        'RandomForest': RandomForestRegressor(n_estimators=100, random_state=42),
        'XGBoost': XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
    }
    
    best_model_name = ""
    best_rmse = float('inf')
    best_model = None
    
    for name, model in models.items():
        print(f"Training {name}...")
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        
        preds = np.maximum(preds, 0) # No negative sales
        
        mae = mean_absolute_error(y_test, preds)
        rmse = np.sqrt(mean_squared_error(y_test, preds))
        mape = mean_absolute_percentage_error(y_test, preds)
        
        print(f"[{name}] MAE: {mae:.2f} | RMSE: {rmse:.2f} | MAPE: {mape:.2f}%")
        
        if rmse < best_rmse:
            best_rmse = rmse
            best_model_name = name
            best_model = model
            
    print(f"\nBest Model: {best_model_name} with RMSE: {best_rmse:.2f}")
    
    model_path = os.path.join(output_dir, 'best_model.pkl')
    joblib.dump(best_model, model_path)
    joblib.dump(features, os.path.join(output_dir, 'model_features.pkl'))
    print(f"Model saved to {model_path}")

if __name__ == "__main__":
    train_and_evaluate(filepath="data/processed_data.csv", output_dir="models")
