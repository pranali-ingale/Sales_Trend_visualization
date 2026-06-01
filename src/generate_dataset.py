"""
Retail Sales Dataset Generator
Generates a realistic retail sales dataset for the Sales Trend Visualization project
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Define business parameters
regions = ['North', 'South', 'East', 'West', 'Central']
product_categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books', 'Toys']
products_by_category = {
    'Electronics': ['Laptop', 'Smartphone', 'Headphones', 'Tablet', 'Smart Watch', 'Camera', 'Speaker'],
    'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Dress', 'Sweater', 'Scarf'],
    'Home & Garden': ['Coffee Maker', 'Blender', 'Lamp', 'Plant Pot', 'Vacuum', 'Microwave', 'Toaster'],
    'Sports': ['Basketball', 'Tennis Racket', 'Yoga Mat', 'Running Shoes', 'Dumbbells', 'Soccer Ball', 'Golf Clubs'],
    'Books': ['Fiction Novel', 'Self-Help Book', 'Textbook', 'Cookbook', 'Biography', 'Magazine', 'Comic Book'],
    'Toys': ['LEGO Set', 'Board Game', 'Doll', 'Action Figure', 'Puzzle', 'Remote Control Car', 'Art Kit']
}

# Price ranges for products
price_ranges = {
    'Electronics': (50, 1500),
    'Clothing': (20, 200),
    'Home & Garden': (30, 300),
    'Sports': (15, 250),
    'Books': (10, 80),
    'Toys': (15, 150)
}

# Generate data for 12 months
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)
date_range = pd.date_range(start_date, end_date, freq='D')

data = []
order_id = 1000

for date in date_range:
    # Daily orders vary by day of week and seasonality
    day_of_week = date.dayofweek
    month = date.month
    
    # More orders on weekends and during holiday seasons
    base_orders = 20 if day_of_week >= 5 else 15
    seasonal_multiplier = 1.3 if month in [11, 12] else 1.0
    daily_orders = int(base_orders * seasonal_multiplier * np.random.uniform(0.8, 1.2))
    
    for _ in range(daily_orders):
        order_id += 1
        
        # Select region with different probabilities
        region = np.random.choice(regions, p=[0.25, 0.20, 0.20, 0.20, 0.15])
        
        # Select product category
        category = np.random.choice(product_categories)
        
        # Select specific product
        product = np.random.choice(products_by_category[category])
        
        # Determine quantity and price
        quantity = np.random.randint(1, 6)
        min_price, max_price = price_ranges[category]
        unit_price = round(np.random.uniform(min_price, max_price), 2)
        
        # Calculate revenue
        revenue = round(quantity * unit_price, 2)
        
        # Calculate profit (margin varies by category)
        profit_margin = np.random.uniform(0.15, 0.35)
        profit = round(revenue * profit_margin, 2)
        
        data.append({
            'Order_ID': order_id,
            'Date': date.strftime('%Y-%m-%d'),
            'Region': region,
            'Product_Category': category,
            'Product_Name': product,
            'Quantity': quantity,
            'Unit_Price': unit_price,
            'Revenue': revenue,
            'Profit': profit
        })

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('data/retail_sales_data.csv', index=False)
print(f"Dataset generated successfully with {len(df)} records")
print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
print(f"Total Revenue: ${df['Revenue'].sum():,.2f}")
print(f"Total Profit: ${df['Profit'].sum():,.2f}")
print("\nDataset preview:")
print(df.head(10))
print("\nDataset statistics:")
print(df.describe())
