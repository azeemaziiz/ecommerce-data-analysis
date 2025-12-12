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
    events = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'events_cleaned.csv'))
    orders = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'orders_cleaned.csv'))
    order_items = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'order_items_cleaned.csv'))
    
    # Convert dates
    events['event_timestamp'] = pd.to_datetime(events['event_timestamp'])
    orders['order_date'] = pd.to_datetime(orders['order_date'])
    
    return events, orders, order_items

def funnel_analysis(events, orders):
    print("Performing Funnel Analysis...")
    
    # Count unique users at each stage
    view_users = events[events['event_type'] == 'view']['user_id'].nunique()
    cart_users = events[events['event_type'] == 'cart']['user_id'].nunique()
    purchase_users = orders['user_id'].nunique()
    
    # Create funnel data
    funnel_data = {
        'Stage': ['View', 'Cart', 'Purchase'],
        'Users': [view_users, cart_users, purchase_users]
    }
    
    df_funnel = pd.DataFrame(funnel_data)
    
    # Calculate conversion rates
    df_funnel['Conversion_Rate'] = (df_funnel['Users'] / df_funnel['Users'].iloc[0] * 100).round(2)
    df_funnel['Drop_Off_Rate'] = 100 - df_funnel['Conversion_Rate']
    
    print("\nFunnel Analysis Results:")
    print(df_funnel)
    
    # Save to CSV
    df_funnel.to_csv(os.path.join(OUTPUT_DIR, 'funnel_analysis.csv'), index=False)
    
    # Visualize funnel
    plt.figure(figsize=(10, 6))
    colors = ['#2ecc71', '#f39c12', '#e74c3c']
    plt.bar(df_funnel['Stage'], df_funnel['Users'], color=colors)
    plt.title('Conversion Funnel: View → Cart → Purchase')
    plt.xlabel('Stage')
    plt.ylabel('Number of Users')
    
    # Add conversion rate labels
    for i, row in df_funnel.iterrows():
        plt.text(i, row['Users'], f"{row['Conversion_Rate']:.1f}%", 
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '8_funnel_analysis.png'))
    plt.close()
    
    # Drop-off visualization
    plt.figure(figsize=(10, 6))
    drop_offs = [0, view_users - cart_users, cart_users - purchase_users]
    stages = ['View', 'View→Cart', 'Cart→Purchase']
    
    plt.bar(stages, drop_offs, color=['#95a5a6', '#e67e22', '#c0392b'])
    plt.title('User Drop-off at Each Stage')
    plt.xlabel('Stage Transition')
    plt.ylabel('Number of Users Lost')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '9_dropoff_analysis.png'))
    plt.close()
    
    return df_funnel

def time_to_purchase_analysis(events, orders):
    print("Analyzing Time to Purchase...")
    
    # Get first view event per user
    first_view = events[events['event_type'] == 'view'].groupby('user_id')['event_timestamp'].min().reset_index()
    first_view.columns = ['user_id', 'first_view_time']
    
    # Get first purchase per user
    first_purchase = orders.groupby('user_id')['order_date'].min().reset_index()
    first_purchase.columns = ['user_id', 'first_purchase_time']
    
    # Merge
    time_to_purchase = first_view.merge(first_purchase, on='user_id', how='inner')
    time_to_purchase['time_to_purchase_hours'] = (
        time_to_purchase['first_purchase_time'] - time_to_purchase['first_view_time']
    ).dt.total_seconds() / 3600
    
    # Filter out negative or unrealistic values
    time_to_purchase = time_to_purchase[time_to_purchase['time_to_purchase_hours'] >= 0]
    
    avg_time = time_to_purchase['time_to_purchase_hours'].mean()
    median_time = time_to_purchase['time_to_purchase_hours'].median()
    
    print(f"Average Time to Purchase: {avg_time:.2f} hours")
    print(f"Median Time to Purchase: {median_time:.2f} hours")
    
    # Save summary
    with open(os.path.join(OUTPUT_DIR, 'time_to_purchase_summary.txt'), 'w') as f:
        f.write(f"Average Time to Purchase: {avg_time:.2f} hours\n")
        f.write(f"Median Time to Purchase: {median_time:.2f} hours\n")
    
    # Histogram
    plt.figure(figsize=(12, 6))
    plt.hist(time_to_purchase['time_to_purchase_hours'], bins=50, edgecolor='black', alpha=0.7)
    plt.title('Distribution of Time to Purchase (Hours)')
    plt.xlabel('Hours from First View to Purchase')
    plt.ylabel('Number of Users')
    plt.axvline(avg_time, color='red', linestyle='--', label=f'Mean: {avg_time:.1f}h')
    plt.axvline(median_time, color='green', linestyle='--', label=f'Median: {median_time:.1f}h')
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '10_time_to_purchase.png'))
    plt.close()

def cart_abandonment_analysis(events, orders):
    print("Analyzing Cart Abandonment...")
    
    # Users who added to cart
    cart_users = events[events['event_type'] == 'cart']['user_id'].unique()
    
    # Users who purchased
    purchase_users = orders['user_id'].unique()
    
    # Users who abandoned cart (added to cart but never purchased)
    abandoned_users = set(cart_users) - set(purchase_users)
    
    print(f"Total users who added to cart: {len(cart_users)}")
    print(f"Users who purchased: {len(purchase_users)}")
    print(f"Users who abandoned cart: {len(abandoned_users)}")
    print(f"Cart abandonment rate: {len(abandoned_users)/len(cart_users)*100:.2f}%")
    
    # Most frequently abandoned products
    abandoned_cart_events = events[
        (events['event_type'] == 'cart') & 
        (events['user_id'].isin(abandoned_users))
    ]
    
    if len(abandoned_cart_events) > 0:
        abandoned_products = abandoned_cart_events['product_id'].value_counts().head(10)
        
        # Save abandoned users list
        pd.DataFrame({'user_id': list(abandoned_users)}).to_csv(
            os.path.join(OUTPUT_DIR, 'abandoned_cart_users.csv'), index=False
        )
        
        # Save abandoned products
        abandoned_products.to_csv(os.path.join(OUTPUT_DIR, 'abandoned_products.csv'))
        
        # Visualize
        plt.figure(figsize=(12, 6))
        plt.bar(range(len(abandoned_products)), abandoned_products.values, color='#e74c3c')
        plt.title('Top 10 Most Frequently Abandoned Products')
        plt.xlabel('Product ID')
        plt.ylabel('Abandonment Count')
        plt.xticks(range(len(abandoned_products)), abandoned_products.index, rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, '11_abandoned_products.png'))
        plt.close()
    
    # Save summary
    with open(os.path.join(OUTPUT_DIR, 'cart_abandonment_summary.txt'), 'w') as f:
        f.write(f"Total users who added to cart: {len(cart_users)}\n")
        f.write(f"Users who purchased: {len(purchase_users)}\n")
        f.write(f"Users who abandoned cart: {len(abandoned_users)}\n")
        f.write(f"Cart abandonment rate: {len(abandoned_users)/len(cart_users)*100:.2f}%\n")

if __name__ == "__main__":
    try:
        events, orders, order_items = load_cleaned_data()
        funnel_analysis(events, orders)
        time_to_purchase_analysis(events, orders)
        cart_abandonment_analysis(events, orders)
        print("\nPhase 2 analysis completed successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
