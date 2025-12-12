import pandas as pd
import os
from datetime import datetime

# Define paths
OUTPUT_DIR = 'output'
CLEAN_DATA_DIR = 'cleaned_data'

def generate_final_report():
    print("Generating Final Comprehensive Report...")
    
    report_lines = []
    report_lines.append("=" * 80)
    report_lines.append("E-COMMERCE DATA ANALYSIS - COMPREHENSIVE REPORT")
    report_lines.append("=" * 80)
    report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("")
    
    # PHASE 1
    report_lines.append("-" * 80)
    report_lines.append("PHASE 1: EXPLORATORY & DESCRIPTIVE ANALYTICS")
    report_lines.append("-" * 80)
    
    if os.path.exists(os.path.join(OUTPUT_DIR, 'sales_summary.txt')):
        with open(os.path.join(OUTPUT_DIR, 'sales_summary.txt'), 'r') as f:
            report_lines.append("\n[SALES OVERVIEW]")
            report_lines.append(f.read())
    
    report_lines.append("\n[VISUALIZATIONS GENERATED]")
    report_lines.append("  - Geographic Distribution")
    report_lines.append("  - User Acquisition Trends")
    report_lines.append("  - Product Performance")
    report_lines.append("  - Sales Trends")
    
    # PHASE 2
    report_lines.append("\n" + "-" * 80)
    report_lines.append("PHASE 2: DIAGNOSTIC ANALYTICS")
    report_lines.append("-" * 80)
    
    if os.path.exists(os.path.join(OUTPUT_DIR, 'funnel_analysis.csv')):
        funnel = pd.read_csv(os.path.join(OUTPUT_DIR, 'funnel_analysis.csv'))
        report_lines.append("\n[CONVERSION FUNNEL]")
        report_lines.append(funnel.to_string(index=False))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, 'cart_abandonment_summary.txt')):
        with open(os.path.join(OUTPUT_DIR, 'cart_abandonment_summary.txt'), 'r') as f:
            report_lines.append("\n[CART ABANDONMENT]")
            report_lines.append(f.read())
    
    # PHASE 3
    report_lines.append("\n" + "-" * 80)
    report_lines.append("PHASE 3: PREDICTIVE ANALYTICS")
    report_lines.append("-" * 80)
    
    if os.path.exists(os.path.join(OUTPUT_DIR, 'high_value_users.csv')):
        high_value = pd.read_csv(os.path.join(OUTPUT_DIR, 'high_value_users.csv'))
        report_lines.append(f"\n[CUSTOMER LIFETIME VALUE]")
        report_lines.append(f"  Top 20% Customers: {len(high_value)} users")
        report_lines.append(f"  Average CLV: ${high_value['historical_clv'].mean():.2f}")
        report_lines.append(f"  Total CLV: ${high_value['historical_clv'].sum():.2f}")
    
    if os.path.exists(os.path.join(OUTPUT_DIR, 'churn_risk_users.csv')):
        churn_risk = pd.read_csv(os.path.join(OUTPUT_DIR, 'churn_risk_users.csv'))
        report_lines.append(f"\n[CHURN PREDICTION]")
        report_lines.append(f"  High-Risk Users: {len(churn_risk)}")
        report_lines.append(f"  Avg Churn Probability: {churn_risk['churn_probability'].mean():.2%}")
    
    # PHASE 4
    report_lines.append("\n" + "-" * 80)
    report_lines.append("PHASE 4: PRESCRIPTIVE ANALYTICS")
    report_lines.append("-" * 80)
    
    if os.path.exists(os.path.join(OUTPUT_DIR, 'sentiment_analysis.csv')):
        sentiment = pd.read_csv(os.path.join(OUTPUT_DIR, 'sentiment_analysis.csv'))
        sentiment_dist = sentiment['sentiment_category'].value_counts()
        report_lines.append("\n[SENTIMENT ANALYSIS]")
        for category, count in sentiment_dist.items():
            report_lines.append(f"  {category}: {count} ({count/len(sentiment)*100:.1f}%)")
    
    # MARKETING STRATEGIES
    report_lines.append("\n" + "=" * 80)
    report_lines.append("ACTIONABLE MARKETING STRATEGIES")
    report_lines.append("=" * 80)
    
    report_lines.append("\n1. HIGH-VALUE LOOKALIKE AUDIENCES")
    report_lines.append("   File: output/high_value_users.csv")
    report_lines.append("   Action: Upload to Google/Meta Ads")
    
    report_lines.append("\n2. CART ABANDONMENT RETARGETING")
    report_lines.append("   File: output/abandoned_cart_users.csv")
    report_lines.append("   Action: Email + Display Ads within 24h")
    
    report_lines.append("\n3. CHURN PREVENTION CAMPAIGN")
    report_lines.append("   File: output/churn_risk_users.csv")
    report_lines.append("   Action: Win-back emails")
    
    report_lines.append("\n4. PERSONALIZED RECOMMENDATIONS")
    report_lines.append("   File: output/user_recommendations.csv")
    report_lines.append("   Action: Integrate with website/email")
    
    # FILES
    report_lines.append("\n" + "=" * 80)
    report_lines.append("FILES GENERATED")
    report_lines.append("=" * 80)
    
    report_lines.append("\n[MARKETING LISTS]")
    report_lines.append("  * high_value_users.csv")
    report_lines.append("  * churn_risk_users.csv")
    report_lines.append("  * abandoned_cart_users.csv")
    report_lines.append("  * user_recommendations.csv")
    
    report_lines.append("\n[ANALYSIS FILES]")
    report_lines.append("  * funnel_analysis.csv")
    report_lines.append("  * sentiment_analysis.csv")
    report_lines.append("  * demand_forecast.csv")
    report_lines.append("  * clv_predictions.csv")
    
    report_lines.append("\n[VISUALIZATIONS]")
    png_files = [f for f in os.listdir(OUTPUT_DIR) if f.endswith('.png')]
    for png in sorted(png_files):
        report_lines.append(f"  * {png}")
    
    report_lines.append("\n" + "=" * 80)
    report_lines.append("END OF REPORT")
    report_lines.append("=" * 80)
    
    # Save
    report_text = "\n".join(report_lines)
    with open(os.path.join(OUTPUT_DIR, 'FINAL_REPORT.txt'), 'w') as f:
        f.write(report_text)
    
    print(report_text)
    print(f"\nFinal report saved to: {os.path.join(OUTPUT_DIR, 'FINAL_REPORT.txt')}")

def create_marketing_summary():
    marketing_guide = """
================================================================================
                    MARKETING ACTION QUICK REFERENCE                        
================================================================================

IMMEDIATE ACTIONS:

1. UPLOAD TO AD PLATFORMS (Priority: HIGH)
   File: output/high_value_users.csv
   Platform: Google Ads, Meta Ads
   Action: Create Lookalike Audiences
   Expected ROI: 3-5x

2. CART ABANDONMENT CAMPAIGN (Priority: HIGH)
   File: output/abandoned_cart_users.csv
   Channel: Email + Display Ads
   Timing: Within 24 hours
   Offer: 5-10% discount
   Expected Recovery Rate: 15-20%

3. CHURN PREVENTION (Priority: MEDIUM)
   File: output/churn_risk_users.csv
   Channel: Email
   Message: "We Miss You" + Exclusive Offer
   Expected Win-Back Rate: 10-15%

4. PERSONALIZATION ENGINE (Priority: MEDIUM)
   File: output/user_recommendations.csv
   Implementation: Website + Email
   Expected Uplift: 20-30% in engagement

================================================================================

KEY METRICS TO TRACK:

* Conversion Rate: View -> Cart -> Purchase
* Cart Abandonment Rate: Currently 13.84%
* Average Order Value (AOV): $595.93
* Customer Lifetime Value (CLV): Top 20% avg $3,661.04
* Churn Rate: Monitor users with >90 days inactivity

================================================================================
"""
    
    with open(os.path.join(OUTPUT_DIR, 'MARKETING_QUICK_GUIDE.txt'), 'w') as f:
        f.write(marketing_guide)
    
    print(marketing_guide)
    print(f"Marketing guide saved to: {os.path.join(OUTPUT_DIR, 'MARKETING_QUICK_GUIDE.txt')}")

if __name__ == "__main__":
    try:
        generate_final_report()
        print("\n" + "="*80 + "\n")
        create_marketing_summary()
        print("\nAll reports generated successfully!")
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
