import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from lifetimes import BetaGeoFitter
from lifetimes.utils import summary_data_from_transaction_data
import os
import warnings
warnings.filterwarnings('ignore')

# Define paths
CLEAN_DATA_DIR = 'cleaned_data'
OUTPUT_DIR = 'output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_cleaned_data():
    print("Loading cleaned data...")
    users = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'users_cleaned.csv'))
    orders = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'orders_cleaned.csv'))
    order_items = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'order_items_cleaned.csv'))
    events = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'events_cleaned.csv'))
    customer_master = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'customer_master.csv'))
    
    # Convert dates
    users['signup_date'] = pd.to_datetime(users['signup_date'])
    orders['order_date'] = pd.to_datetime(orders['order_date'])
    events['event_timestamp'] = pd.to_datetime(events['event_timestamp'])
    
    return users, orders, order_items, events, customer_master

def clv_prediction(orders):
    print("Performing CLV Prediction...")
    
    # Historical CLV
    historical_clv = orders.groupby('user_id')['total_amount'].sum().reset_index()
    historical_clv.columns = ['user_id', 'historical_clv']
    historical_clv = historical_clv.sort_values('historical_clv', ascending=False)
    
    # Save top customers
    top_20_percent = int(len(historical_clv) * 0.2)
    high_value_users = historical_clv.head(top_20_percent)
    high_value_users.to_csv(os.path.join(OUTPUT_DIR, 'high_value_users.csv'), index=False)
    
    print(f"Top 20% customers ({top_20_percent} users) saved to high_value_users.csv")
    print(f"Average CLV of top 20%: ${high_value_users['historical_clv'].mean():.2f}")
    
    # Visualize CLV distribution
    plt.figure(figsize=(12, 6))
    plt.hist(historical_clv['historical_clv'], bins=50, edgecolor='black', alpha=0.7)
    plt.title('Customer Lifetime Value Distribution')
    plt.xlabel('CLV ($)')
    plt.ylabel('Number of Customers')
    plt.axvline(historical_clv['historical_clv'].mean(), color='red', linestyle='--', 
                label=f"Mean: ${historical_clv['historical_clv'].mean():.2f}")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '12_clv_distribution.png'))
    plt.close()
    
    # BG/NBD Model for predictive CLV
    try:
        print("Running BG/NBD model...")
        # Prepare data for lifetimes
        orders_for_rfm = orders[['user_id', 'order_date', 'total_amount']].copy()
        orders_for_rfm.columns = ['customer_id', 'order_date', 'monetary_value']
        
        # Get observation period
        max_date = orders_for_rfm['order_date'].max()
        
        # Create RFM summary
        rfm = summary_data_from_transaction_data(
            orders_for_rfm,
            'customer_id',
            'order_date',
            monetary_value_col='monetary_value',
            observation_period_end=max_date
        )
        
        # Fit BG/NBD model
        bgf = BetaGeoFitter(penalizer_coef=0.0)
        bgf.fit(rfm['frequency'], rfm['recency'], rfm['T'])
        
        # Predict purchases in next 30 days
        rfm['predicted_purchases_30d'] = bgf.conditional_expected_number_of_purchases_up_to_time(
            30,
            rfm['frequency'],
            rfm['recency'],
            rfm['T']
        )
        
        # Estimate future CLV (simple: predicted purchases * average monetary value)
        rfm['predicted_clv_30d'] = rfm['predicted_purchases_30d'] * rfm['monetary_value']
        
        # Save predictions
        rfm_output = rfm[['predicted_purchases_30d', 'predicted_clv_30d']].reset_index()
        rfm_output.to_csv(os.path.join(OUTPUT_DIR, 'clv_predictions.csv'), index=False)
        
        print("BG/NBD model completed successfully")
        
    except Exception as e:
        print(f"BG/NBD model error (this is optional): {e}")
    
    return historical_clv

def churn_prediction(customer_master, orders):
    print("Performing Churn Prediction...")
    
    # Define churn: no purchase in last 90 days
    max_date = pd.to_datetime(orders['order_date']).max()
    
    # Prepare features
    features = customer_master[['user_id', 'frequency', 'monetary_value', 'avg_order_value', 'recency']].copy()
    features = features.fillna(0)
    
    # Define churn label (1 = churned, 0 = active)
    features['churned'] = (features['recency'] > 90).astype(int)
    
    # Handle cases where recency is NaN (never purchased)
    features['churned'] = features['churned'].fillna(1)
    
    print(f"Churned users: {features['churned'].sum()}")
    print(f"Active users: {(1-features['churned']).sum()}")
    
    # Prepare training data
    X = features[['frequency', 'monetary_value', 'avg_order_value', 'recency']]
    y = features['churned']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # Train Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
    rf_model.fit(X_train, y_train)
    
    # Predictions
    y_pred = rf_model.predict(X_test)
    y_pred_proba = rf_model.predict_proba(X_test)[:, 1]
    
    # Evaluate
    print("\nChurn Prediction Model Performance:")
    print(classification_report(y_test, y_pred))
    
    # Predict on all customers
    features['churn_probability'] = rf_model.predict_proba(X)[:, 1]
    
    # Identify high-risk customers (>70% churn probability)
    churn_risk_users = features[features['churn_probability'] > 0.7][['user_id', 'churn_probability']]
    churn_risk_users = churn_risk_users.sort_values('churn_probability', ascending=False)
    churn_risk_users.to_csv(os.path.join(OUTPUT_DIR, 'churn_risk_users.csv'), index=False)
    
    print(f"\nHigh-risk churn users (>70% probability): {len(churn_risk_users)}")
    
    # Visualize feature importance
    feature_importance = pd.DataFrame({
        'feature': X.columns,
        'importance': rf_model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(data=feature_importance, x='importance', y='feature', palette='viridis')
    plt.title('Feature Importance for Churn Prediction')
    plt.xlabel('Importance')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '13_churn_feature_importance.png'))
    plt.close()
    
    # Confusion matrix
    plt.figure(figsize=(8, 6))
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title('Churn Prediction Confusion Matrix')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '14_churn_confusion_matrix.png'))
    plt.close()

def demand_forecasting(order_items):
    print("Performing Demand Forecasting...")
    
    # Aggregate daily sales
    order_items_with_date = order_items.copy()
    
    # We need order_date, so merge with orders
    orders = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'orders_cleaned.csv'))
    orders['order_date'] = pd.to_datetime(orders['order_date'])
    
    order_items_with_date = order_items.merge(orders[['order_id', 'order_date']], on='order_id')
    
    # Daily demand
    daily_demand = order_items_with_date.groupby('order_date')['quantity'].sum().reset_index()
    daily_demand.columns = ['date', 'quantity']
    daily_demand = daily_demand.sort_values('date')
    
    # Simple moving average forecast (7-day and 30-day)
    daily_demand['MA_7'] = daily_demand['quantity'].rolling(window=7).mean()
    daily_demand['MA_30'] = daily_demand['quantity'].rolling(window=30).mean()
    
    # Save forecast
    daily_demand.to_csv(os.path.join(OUTPUT_DIR, 'demand_forecast.csv'), index=False)
    
    # Visualize
    plt.figure(figsize=(14, 6))
    plt.plot(daily_demand['date'], daily_demand['quantity'], label='Actual Demand', alpha=0.6)
    plt.plot(daily_demand['date'], daily_demand['MA_7'], label='7-Day MA', linewidth=2)
    plt.plot(daily_demand['date'], daily_demand['MA_30'], label='30-Day MA', linewidth=2)
    plt.title('Daily Demand Forecast')
    plt.xlabel('Date')
    plt.ylabel('Quantity Sold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '15_demand_forecast.png'))
    plt.close()
    
    print("Demand forecasting completed")

if __name__ == "__main__":
    try:
        users, orders, order_items, events, customer_master = load_cleaned_data()
        clv_prediction(orders)
        churn_prediction(customer_master, orders)
        demand_forecasting(order_items)
        print("\nPhase 3 analysis completed successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
