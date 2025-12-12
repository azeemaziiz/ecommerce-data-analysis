import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Define paths
CLEAN_DATA_DIR = 'cleaned_data'
OUTPUT_DIR = 'output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_cleaned_data():
    print("Loading cleaned data...")
    users = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'users_cleaned.csv'))
    orders = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'orders_cleaned.csv'))
    order_items = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'order_items_cleaned.csv'))
    products = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'products_cleaned.csv'))
    
    # Convert dates back to datetime (CSV loses this info)
    users['signup_date'] = pd.to_datetime(users['signup_date'])
    orders['order_date'] = pd.to_datetime(orders['order_date'])
    
    return users, orders, order_items, products

def analyze_demographics(users):
    print("Analyzing Demographics...")
    
    # 1. Geographic Distribution (Top 10 Cities)
    plt.figure(figsize=(12, 6))
    city_counts = users['city'].value_counts().head(10)
    sns.barplot(x=city_counts.values, y=city_counts.index, palette='viridis')
    plt.title('Top 10 Cities by User Density')
    plt.xlabel('Number of Users')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '1_geo_distribution.png'))
    plt.close()
    
    # 2. Acquisition Rate (Signups over time)
    plt.figure(figsize=(12, 6))
    users['signup_month'] = users['signup_date'].dt.to_period('M')
    signup_trends = users.groupby('signup_month').size()
    signup_trends.plot(kind='line', marker='o')
    plt.title('User Acquisition Over Time (Monthly)')
    plt.xlabel('Month')
    plt.ylabel('New Users')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '2_acquisition_rate.png'))
    plt.close()
    
    # 3. Demographic Split (Gender)
    plt.figure(figsize=(8, 6))
    gender_counts = users['gender'].value_counts()
    plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
    plt.title('User Distribution by Gender')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '3_gender_split.png'))
    plt.close()

def analyze_product_performance(order_items, products):
    print("Analyzing Product Performance...")
    
    # Merge order_items with products
    merged_items = order_items.merge(products, on='product_id', how='left')
    
    # 1. Best Sellers (by Revenue)
    top_products = merged_items.groupby('product_name')['item_total'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(12, 8))
    sns.barplot(x=top_products.values, y=top_products.index, palette='magma')
    plt.title('Top 10 Best-Selling Products by Revenue')
    plt.xlabel('Total Revenue')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '4_top_products_revenue.png'))
    plt.close()
    
    # 2. Category Performance
    category_revenue = merged_items.groupby('category')['item_total'].sum().sort_values(ascending=False)
    
    plt.figure(figsize=(12, 6))
    sns.barplot(x=category_revenue.values, y=category_revenue.index, palette='coolwarm')
    plt.title('Revenue by Category')
    plt.xlabel('Total Revenue')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '5_category_performance.png'))
    plt.close()
    
    # 3. Price Elasticity Proxy (Price vs Quantity Sold)
    # Aggregate quantity sold per product
    product_stats = merged_items.groupby('product_id').agg({
        'quantity': 'sum',
        'item_price': 'mean' # Assuming price is constant, taking mean
    })
    
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=product_stats, x='item_price', y='quantity', alpha=0.6)
    plt.title('Price Elasticity Proxy: Price vs. Total Quantity Sold')
    plt.xlabel('Price')
    plt.ylabel('Total Quantity Sold')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '6_price_elasticity.png'))
    plt.close()

def analyze_sales_trends(orders):
    print("Analyzing Sales Trends...")
    
    # 1. Seasonality (Daily Sales)
    daily_sales = orders.groupby('order_date')['total_amount'].sum()
    
    plt.figure(figsize=(14, 6))
    daily_sales.plot()
    plt.title('Daily Sales Trends')
    plt.xlabel('Date')
    plt.ylabel('Total Sales Amount')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '7_daily_sales.png'))
    plt.close()
    
    # 2. Average Order Value (AOV)
    aov = orders['total_amount'].mean()
    print(f"Average Order Value (AOV): ${aov:.2f}")
    
    # Save AOV to a text file
    with open(os.path.join(OUTPUT_DIR, 'sales_summary.txt'), 'w') as f:
        f.write(f"Average Order Value (AOV): ${aov:.2f}\n")
        f.write(f"Total Orders: {len(orders)}\n")
        f.write(f"Total Revenue: ${orders['total_amount'].sum():.2f}\n")

if __name__ == "__main__":
    try:
        users, orders, order_items, products = load_cleaned_data()
        analyze_demographics(users)
        analyze_product_performance(order_items, products)
        analyze_sales_trends(orders)
        print("Phase 1 analysis completed successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
