import pandas as pd
import numpy as np
import os

# Define paths
DATA_DIR = 'ecommerce-data'
CLEAN_DATA_DIR = 'cleaned_data'
OUTPUT_DIR = 'output'

# Create directories if they don't exist
os.makedirs(CLEAN_DATA_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_data():
    print("Loading data...")
    users = pd.read_csv(os.path.join(DATA_DIR, 'users.csv'))
    orders = pd.read_csv(os.path.join(DATA_DIR, 'orders.csv'))
    order_items = pd.read_csv(os.path.join(DATA_DIR, 'order_items.csv'))
    products = pd.read_csv(os.path.join(DATA_DIR, 'products.csv'))
    events = pd.read_csv(os.path.join(DATA_DIR, 'events.csv'))
    reviews = pd.read_csv(os.path.join(DATA_DIR, 'reviews.csv'))
    return users, orders, order_items, products, events, reviews

def clean_data(users, orders, order_items, products, events, reviews):
    print("Cleaning data...")
    
    # 1. Convert timestamps to DateTime
    print("- Converting timestamps...")
    users['signup_date'] = pd.to_datetime(users['signup_date'])
    orders['order_date'] = pd.to_datetime(orders['order_date'])
    events['event_timestamp'] = pd.to_datetime(events['event_timestamp'])
    reviews['review_date'] = pd.to_datetime(reviews['review_date'])
    
    # 2. Handle negative values
    print("- Handling negative values...")
    # Check for negative prices in products and order_items
    products['price'] = products['price'].abs()
    order_items['item_price'] = order_items['item_price'].abs()
    
    # Check for negative total_amount in orders
    orders['total_amount'] = orders['total_amount'].abs()
    
    # 3. Handle missing values (Basic handling)
    print("- Handling missing values...")
    # For simplicity in this phase, we'll just drop rows with critical missing IDs if any
    orders.dropna(subset=['user_id'], inplace=True)
    order_items.dropna(subset=['order_id', 'product_id'], inplace=True)
    events.dropna(subset=['user_id'], inplace=True)
    
    return users, orders, order_items, products, events, reviews

def create_customer_master(users, orders, reviews):
    print("Creating Master Customer Table...")
    
    # Aggregations from orders
    user_orders = orders.groupby('user_id').agg({
        'order_id': 'count',
        'total_amount': ['sum', 'mean'],
        'order_date': 'max'
    }).reset_index()
    
    user_orders.columns = ['user_id', 'frequency', 'monetary_value', 'avg_order_value', 'last_purchase_date']
    
    # Recency (days since last purchase)
    # Assuming "current date" is the max date in the dataset + 1 day for calculation
    max_date = orders['order_date'].max()
    user_orders['recency'] = (max_date - user_orders['last_purchase_date']).dt.days
    
    # Aggregations from reviews
    user_reviews = reviews.groupby('user_id')['rating'].mean().reset_index()
    user_reviews.columns = ['user_id', 'average_rating_given']
    
    # Merge with users table
    customer_master = users.merge(user_orders, on='user_id', how='left')
    customer_master = customer_master.merge(user_reviews, on='user_id', how='left')
    
    # Fill NaNs for users with no orders/reviews
    customer_master['frequency'] = customer_master['frequency'].fillna(0)
    customer_master['monetary_value'] = customer_master['monetary_value'].fillna(0)
    customer_master['avg_order_value'] = customer_master['avg_order_value'].fillna(0)
    # For recency, if no purchase, maybe set to a high number or NaN. Keeping NaN for now or max+1
    
    return customer_master

def save_data(users, orders, order_items, products, events, reviews, customer_master):
    print(f"Saving cleaned data to {CLEAN_DATA_DIR}...")
    users.to_csv(os.path.join(CLEAN_DATA_DIR, 'users_cleaned.csv'), index=False)
    orders.to_csv(os.path.join(CLEAN_DATA_DIR, 'orders_cleaned.csv'), index=False)
    order_items.to_csv(os.path.join(CLEAN_DATA_DIR, 'order_items_cleaned.csv'), index=False)
    products.to_csv(os.path.join(CLEAN_DATA_DIR, 'products_cleaned.csv'), index=False)
    events.to_csv(os.path.join(CLEAN_DATA_DIR, 'events_cleaned.csv'), index=False)
    reviews.to_csv(os.path.join(CLEAN_DATA_DIR, 'reviews_cleaned.csv'), index=False)
    
    customer_master.to_csv(os.path.join(CLEAN_DATA_DIR, 'customer_master.csv'), index=False)
    print("Data saving complete.")

if __name__ == "__main__":
    try:
        users, orders, order_items, products, events, reviews = load_data()
        users, orders, order_items, products, events, reviews = clean_data(users, orders, order_items, products, events, reviews)
        customer_master = create_customer_master(users, orders, reviews)
        save_data(users, orders, order_items, products, events, reviews, customer_master)
        print("Data cleaning pipeline completed successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
