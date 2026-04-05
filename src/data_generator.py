import pandas as pd
import numpy as np
from datetime import timedelta
import os

def generate_synthetic_data(num_products=5, days=730, output_dir="../data"):
    """
    Generates realistic synthetic supply chain sales data.
    """
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    start_date = pd.to_datetime('2022-01-01')
    dates = [start_date + timedelta(days=i) for i in range(days)]
    
    # Product categories and baseline information
    categories = ['Electronics', 'Clothing', 'Home', 'Grocery', 'Toys']
    products = []
    
    np.random.seed(42)
    
    for i in range(num_products):
        product_id = f"PRD_{100 + i}"
        category = np.random.choice(categories)
        base_price = round(np.random.uniform(10.0, 500.0), 2)
        base_demand = np.random.randint(20, 100)
        
        # Determine seasonality config by category
        if category == 'Toys':
            holiday_boost = 3.0 # Big boost in Q4
            weekend_boost = 1.5
        elif category == 'Electronics':
            holiday_boost = 2.0
            weekend_boost = 1.2
        elif category == 'Grocery':
            holiday_boost = 1.1
            weekend_boost = 1.3
        else:
            holiday_boost = 1.5
            weekend_boost = 1.3
            
        products.append({
            'product_id': product_id,
            'category': category,
            'base_price': base_price,
            'base_demand': base_demand,
            'holiday_boost': holiday_boost,
            'weekend_boost': weekend_boost
        })
        
    all_data = []
    
    for date in dates:
        # Day level features
        day_of_week = date.weekday() # 0 = Monday, 6 = Sunday
        month = date.month
        is_weekend = 1 if day_of_week >= 5 else 0
        
        # Simulate Holidays (e.g., Nov/Dec shopping season)
        is_holiday = 1 if month in [11, 12] else 0
        
        # Weather influence (simplification: 1=Sunny, 2=Rainy, 3=Snow)
        weather = np.random.choice([1, 2, 3], p=[0.7, 0.2, 0.1])
        
        for p in products:
            # Base daily demand
            demand = p['base_demand']
            
            # Weekend effect
            if is_weekend:
                demand *= p['weekend_boost']
                
            # Holiday seasonality
            if is_holiday:
                demand *= p['holiday_boost']
                
            # Random noise / fluctuation
            noise = np.random.normal(0, demand * 0.1)
            demand = demand + noise
            
            # Discount logic (randomly 10% to 30% off, 10% chance)
            discount = 0.0
            if np.random.random() < 0.1:
                discount = round(np.random.uniform(0.1, 0.3), 2)
                demand *= (1 + discount * 1.5) # Increased demand on discount
                
            final_demand = max(0, int(round(demand))) # must be positive integer
            
            # Sales quantity cannot be less than 0
            all_data.append({
                'date': date.strftime('%Y-%m-%d'),
                'product_id': p['product_id'],
                'category': p['category'],
                'price': round(p['base_price'] * (1 - discount), 2),
                'discount': discount,
                'is_weekend': is_weekend,
                'is_holiday': is_holiday,
                'weather': weather,
                'sales_quantity': final_demand
            })
            
    df = pd.DataFrame(all_data)
    
    # Save to CSV
    file_path = os.path.join(output_dir, 'synthetic_sales_data.csv')
    df.to_csv(file_path, index=False)
    print(f"Dataset generated successfully at: {file_path}")
    print(f"Shape: {df.shape}")
    
    return df

if __name__ == "__main__":
    # Generate 2 years of daily data for 10 products
    generate_synthetic_data(num_products=10, days=730, output_dir="data")
