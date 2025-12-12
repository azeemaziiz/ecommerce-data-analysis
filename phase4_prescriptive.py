import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
from textblob import TextBlob
from sklearn.metrics.pairwise import cosine_similarity
import os
import warnings
warnings.filterwarnings('ignore')

# Define paths
CLEAN_DATA_DIR = 'cleaned_data'
OUTPUT_DIR = 'output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_cleaned_data():
    print("Loading cleaned data...")
    order_items = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'order_items_cleaned.csv'))
    reviews = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'reviews_cleaned.csv'))
    events = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'events_cleaned.csv'))
    products = pd.read_csv(os.path.join(CLEAN_DATA_DIR, 'products_cleaned.csv'))
    
    return order_items, reviews, events, products

def market_basket_analysis(order_items):
    print("Performing Market Basket Analysis...")
    
    # Create basket (list of products per order)
    basket = order_items.groupby('order_id')['product_id'].apply(list).reset_index()
    
    # Convert to transaction format
    transactions = basket['product_id'].tolist()
    
    # Use TransactionEncoder
    te = TransactionEncoder()
    te_ary = te.fit(transactions).transform(transactions)
    df_encoded = pd.DataFrame(te_ary, columns=te.columns_)
    
    # Apply Apriori algorithm
    print("Running Apriori algorithm...")
    frequent_itemsets = apriori(df_encoded, min_support=0.005, use_colnames=True)
    
    if len(frequent_itemsets) > 0:
        # Generate association rules
        rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.0)
        rules = rules.sort_values('lift', ascending=False)
        
        # Save top rules
        top_rules = rules.head(20)
        top_rules.to_csv(os.path.join(OUTPUT_DIR, 'market_basket_rules.csv'), index=False)
        
        print(f"Found {len(rules)} association rules")
        print("\nTop 5 Product Associations:")
        print(top_rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head())
        
        # Visualize top rules
        plt.figure(figsize=(12, 8))
        top_10 = rules.head(10)
        
        # Create labels for rules
        labels = [f"{list(row['antecedents'])[0]} → {list(row['consequents'])[0]}" 
                  for _, row in top_10.iterrows()]
        
        plt.barh(range(len(top_10)), top_10['lift'].values, color='teal')
        plt.yticks(range(len(top_10)), labels)
        plt.xlabel('Lift')
        plt.title('Top 10 Product Association Rules (by Lift)')
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, '16_market_basket_rules.png'))
        plt.close()
        
        # Support vs Confidence scatter
        plt.figure(figsize=(10, 6))
        plt.scatter(rules['support'], rules['confidence'], alpha=0.5, c=rules['lift'], cmap='viridis')
        plt.colorbar(label='Lift')
        plt.xlabel('Support')
        plt.ylabel('Confidence')
        plt.title('Association Rules: Support vs Confidence (colored by Lift)')
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, '17_support_confidence_scatter.png'))
        plt.close()
    else:
        print("No frequent itemsets found. Try lowering min_support.")

def sentiment_analysis(reviews):
    print("Performing Sentiment Analysis...")
    
    # Analyze sentiment using TextBlob
    def get_sentiment(text):
        try:
            if pd.isna(text):
                return 0
            blob = TextBlob(str(text))
            return blob.sentiment.polarity
        except:
            return 0
    
    reviews['sentiment_score'] = reviews['review_text'].apply(get_sentiment)
    
    # Categorize sentiment
    def categorize_sentiment(score):
        if score > 0.1:
            return 'Positive'
        elif score < -0.1:
            return 'Negative'
        else:
            return 'Neutral'
    
    reviews['sentiment_category'] = reviews['sentiment_score'].apply(categorize_sentiment)
    
    # Save results
    reviews[['user_id', 'product_id', 'rating', 'sentiment_score', 'sentiment_category']].to_csv(
        os.path.join(OUTPUT_DIR, 'sentiment_analysis.csv'), index=False
    )
    
    print("\nSentiment Distribution:")
    print(reviews['sentiment_category'].value_counts())
    
    # Visualize sentiment distribution
    plt.figure(figsize=(10, 6))
    sentiment_counts = reviews['sentiment_category'].value_counts()
    colors = {'Positive': '#2ecc71', 'Neutral': '#95a5a6', 'Negative': '#e74c3c'}
    plt.bar(sentiment_counts.index, sentiment_counts.values, 
            color=[colors[x] for x in sentiment_counts.index])
    plt.title('Sentiment Distribution of Reviews')
    plt.xlabel('Sentiment')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '18_sentiment_distribution.png'))
    plt.close()
    
    # Correlation: Rating vs Sentiment
    plt.figure(figsize=(10, 6))
    plt.scatter(reviews['rating'], reviews['sentiment_score'], alpha=0.3)
    plt.xlabel('Rating')
    plt.ylabel('Sentiment Score')
    plt.title('Rating vs Sentiment Score Correlation')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, '19_rating_sentiment_correlation.png'))
    plt.close()
    
    # Find discrepancies (high rating but negative sentiment)
    discrepancies = reviews[(reviews['rating'] >= 4) & (reviews['sentiment_score'] < -0.1)]
    print(f"\nFound {len(discrepancies)} reviews with high rating but negative sentiment")
    
    if len(discrepancies) > 0:
        discrepancies[['user_id', 'product_id', 'rating', 'sentiment_score', 'review_text']].head(10).to_csv(
            os.path.join(OUTPUT_DIR, 'sentiment_discrepancies.csv'), index=False
        )

def recommender_system(events, reviews, products):
    print("Building Recommender System...")
    
    # Collaborative Filtering: User-Product interaction matrix
    # Use view events as implicit feedback
    user_product_views = events[events['event_type'] == 'view'].groupby(['user_id', 'product_id']).size().reset_index()
    user_product_views.columns = ['user_id', 'product_id', 'view_count']
    
    # Create pivot table
    interaction_matrix = user_product_views.pivot_table(
        index='user_id', 
        columns='product_id', 
        values='view_count', 
        fill_value=0
    )
    
    # Compute user similarity (cosine similarity)
    print("Computing user similarity matrix...")
    user_similarity = cosine_similarity(interaction_matrix)
    user_similarity_df = pd.DataFrame(
        user_similarity, 
        index=interaction_matrix.index, 
        columns=interaction_matrix.index
    )
    
    # Function to get recommendations for a user
    def get_recommendations(user_id, top_n=5):
        if user_id not in user_similarity_df.index:
            return []
        
        # Get similar users
        similar_users = user_similarity_df[user_id].sort_values(ascending=False)[1:11]  # Top 10 similar users
        
        # Get products viewed by similar users but not by target user
        user_viewed = set(interaction_matrix.loc[user_id][interaction_matrix.loc[user_id] > 0].index)
        
        recommendations = {}
        for similar_user in similar_users.index:
            similar_user_products = set(interaction_matrix.loc[similar_user][interaction_matrix.loc[similar_user] > 0].index)
            new_products = similar_user_products - user_viewed
            
            for product in new_products:
                if product not in recommendations:
                    recommendations[product] = 0
                recommendations[product] += similar_users[similar_user]
        
        # Sort by score
        sorted_recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
        return [prod for prod, score in sorted_recommendations[:top_n]]
    
    # Generate recommendations for a sample of users
    sample_users = interaction_matrix.index[:100]  # First 100 users
    recommendations_list = []
    
    for user in sample_users:
        recs = get_recommendations(user, top_n=5)
        recommendations_list.append({
            'user_id': user,
            'recommended_products': recs
        })
    
    # Save recommendations
    rec_df = pd.DataFrame(recommendations_list)
    rec_df.to_csv(os.path.join(OUTPUT_DIR, 'user_recommendations.csv'), index=False)
    
    print(f"Generated recommendations for {len(sample_users)} users")
    
    # Content-Based Filtering: Product similarity based on category
    print("Building content-based recommendations...")
    
    # Create product feature matrix (one-hot encode category)
    product_features = pd.get_dummies(products[['product_id', 'category']], columns=['category'])
    product_features = product_features.set_index('product_id')
    
    # Compute product similarity
    product_similarity = cosine_similarity(product_features)
    product_similarity_df = pd.DataFrame(
        product_similarity,
        index=product_features.index,
        columns=product_features.index
    )
    
    # Function to get similar products
    def get_similar_products(product_id, top_n=5):
        if product_id not in product_similarity_df.index:
            return []
        
        similar_products = product_similarity_df[product_id].sort_values(ascending=False)[1:top_n+1]
        return similar_products.index.tolist()
    
    # Generate similar products for top products
    top_products = products['product_id'].head(20)
    similar_products_list = []
    
    for product in top_products:
        similar = get_similar_products(product, top_n=5)
        similar_products_list.append({
            'product_id': product,
            'similar_products': similar
        })
    
    # Save
    similar_df = pd.DataFrame(similar_products_list)
    similar_df.to_csv(os.path.join(OUTPUT_DIR, 'similar_products.csv'), index=False)
    
    print("Content-based recommendations completed")

if __name__ == "__main__":
    try:
        order_items, reviews, events, products = load_cleaned_data()
        market_basket_analysis(order_items)
        sentiment_analysis(reviews)
        recommender_system(events, reviews, products)
        print("\nPhase 4 analysis completed successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
