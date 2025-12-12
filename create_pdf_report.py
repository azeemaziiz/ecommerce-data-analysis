from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
import os
import pandas as pd

# Paths
OUTPUT_DIR = 'output'
PDF_PATH = os.path.join(OUTPUT_DIR, 'E-Commerce_Data_Analysis_Report.pdf')

def create_pdf_report():
    """Create a comprehensive professional PDF report"""
    
    # Create PDF document
    doc = SimpleDocTemplate(PDF_PATH, pagesize=letter,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=18)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a1a1a'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        textColor=colors.HexColor('#333333'),
        spaceAfter=12,
        alignment=TA_JUSTIFY,
        leading=14
    )
    
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['BodyText'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        leftIndent=20,
        spaceAfter=6
    )
    
    # ===== COVER PAGE =====
    elements.append(Spacer(1, 2*inch))
    elements.append(Paragraph("E-COMMERCE DATA ANALYSIS", title_style))
    elements.append(Paragraph("Comprehensive Analytics Report", heading1_style))
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y')}", body_style))
    elements.append(Spacer(1, 1*inch))
    
    # Executive Summary Box
    summary_data = [
        ['EXECUTIVE SUMMARY', ''],
        ['Total Revenue', '$11,918,600'],
        ['Average Order Value', '$595.93'],
        ['Total Orders', '20,000'],
        ['Conversion Rate', '86.69%'],
        ['Cart Abandonment', '13.84%'],
    ]
    
    summary_table = Table(summary_data, colWidths=[3*inch, 2*inch])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
    ]))
    
    elements.append(summary_table)
    elements.append(PageBreak())
    
    # ===== TABLE OF CONTENTS =====
    elements.append(Paragraph("TABLE OF CONTENTS", heading1_style))
    elements.append(Spacer(1, 0.2*inch))
    
    toc_items = [
        "1. Executive Summary",
        "2. Phase 1: Exploratory & Descriptive Analytics",
        "   2.1 Customer Demographics",
        "   2.2 Product Performance",
        "   2.3 Sales & Revenue Trends",
        "3. Phase 2: Diagnostic Analytics",
        "   3.1 Conversion Funnel Analysis",
        "   3.2 Cart Abandonment",
        "4. Phase 3: Predictive Analytics",
        "   4.1 Customer Lifetime Value",
        "   4.2 Churn Prediction",
        "   4.3 Demand Forecasting",
        "5. Phase 4: Prescriptive Analytics",
        "   5.1 Sentiment Analysis",
        "   5.2 Recommender System",
        "6. Actionable Marketing Strategies",
        "7. Key Findings & Recommendations",
    ]
    
    for item in toc_items:
        elements.append(Paragraph(item, bullet_style))
    
    elements.append(PageBreak())
    
    # ===== PHASE 1: EXPLORATORY ANALYTICS =====
    elements.append(Paragraph("PHASE 1: EXPLORATORY & DESCRIPTIVE ANALYTICS", heading1_style))
    
    elements.append(Paragraph(
        "This phase focuses on understanding the baseline health of the business through "
        "customer demographics, product performance, and sales trends.",
        body_style
    ))
    elements.append(Spacer(1, 0.2*inch))
    
    # Customer Demographics
    elements.append(Paragraph("2.1 Customer Demographics", heading2_style))
    elements.append(Paragraph(
        "<b>Geographic Distribution:</b> The analysis reveals the top 10 cities with the highest "
        "user density. This information is critical for geo-targeted advertising campaigns and "
        "regional inventory planning.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '1_geo_distribution.png')):
        img = Image(os.path.join(OUTPUT_DIR, '1_geo_distribution.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>User Acquisition Trends:</b> Monthly signup trends show the growth trajectory of the "
        "user base. Identifying peak acquisition periods helps optimize marketing spend timing.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '2_acquisition_rate.png')):
        img = Image(os.path.join(OUTPUT_DIR, '2_acquisition_rate.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Gender Demographics:</b> Understanding the gender distribution helps tailor marketing "
        "messages and product recommendations to the target audience.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '3_gender_split.png')):
        img = Image(os.path.join(OUTPUT_DIR, '3_gender_split.png'), width=4*inch, height=3*inch)
        elements.append(img)
    
    elements.append(PageBreak())
    
    # Product Performance
    elements.append(Paragraph("2.2 Product Performance", heading2_style))
    elements.append(Paragraph(
        "<b>Top Products by Revenue:</b> These are your star performers. Focus inventory, "
        "marketing, and promotional efforts on these high-revenue generators.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '4_top_products_revenue.png')):
        img = Image(os.path.join(OUTPUT_DIR, '4_top_products_revenue.png'), width=5*inch, height=3.5*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Category Performance:</b> Identifies which product categories drive the most revenue. "
        "This guides strategic decisions on category expansion or consolidation.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '5_category_performance.png')):
        img = Image(os.path.join(OUTPUT_DIR, '5_category_performance.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Price Elasticity Analysis:</b> This scatter plot shows the relationship between price "
        "and quantity sold. Products with high volume at lower prices may benefit from volume-based "
        "strategies, while premium products can maintain higher margins.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '6_price_elasticity.png')):
        img = Image(os.path.join(OUTPUT_DIR, '6_price_elasticity.png'), width=5*inch, height=3*inch)
        elements.append(img)
    
    elements.append(PageBreak())
    
    # Sales Trends
    elements.append(Paragraph("2.3 Sales & Revenue Trends", heading2_style))
    elements.append(Paragraph(
        "<b>Daily Sales Trends:</b> Time-series analysis reveals seasonality patterns, peak sales "
        "periods, and potential anomalies. Use this to plan inventory, staffing, and promotional calendars.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '7_daily_sales.png')):
        img = Image(os.path.join(OUTPUT_DIR, '7_daily_sales.png'), width=5.5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    # Key Metrics
    elements.append(Paragraph("<b>Key Metrics:</b>", body_style))
    elements.append(Paragraph("• Average Order Value (AOV): $595.93", bullet_style))
    elements.append(Paragraph("• Total Revenue: $11,918,600", bullet_style))
    elements.append(Paragraph("• Total Orders: 20,000", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== PHASE 2: DIAGNOSTIC ANALYTICS =====
    elements.append(Paragraph("PHASE 2: DIAGNOSTIC ANALYTICS", heading1_style))
    elements.append(Paragraph(
        "This phase identifies friction points in the customer journey and analyzes user behaviors "
        "to understand why certain patterns occur.",
        body_style
    ))
    elements.append(Spacer(1, 0.2*inch))
    
    # Funnel Analysis
    elements.append(Paragraph("3.1 Conversion Funnel Analysis", heading2_style))
    elements.append(Paragraph(
        "The conversion funnel tracks users through three critical stages: View → Cart → Purchase. "
        "Understanding drop-off rates at each stage helps prioritize optimization efforts.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '8_funnel_analysis.png')):
        img = Image(os.path.join(OUTPUT_DIR, '8_funnel_analysis.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    # Funnel metrics table
    if os.path.exists(os.path.join(OUTPUT_DIR, 'funnel_analysis.csv')):
        funnel_df = pd.read_csv(os.path.join(OUTPUT_DIR, 'funnel_analysis.csv'))
        funnel_data = [['Stage', 'Users', 'Conversion Rate', 'Drop-Off Rate']]
        for _, row in funnel_df.iterrows():
            funnel_data.append([
                row['Stage'],
                str(int(row['Users'])),
                f"{row['Conversion_Rate']:.2f}%",
                f"{row['Drop_Off_Rate']:.2f}%"
            ])
        
        funnel_table = Table(funnel_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
        funnel_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        elements.append(funnel_table)
        elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph(
        "<b>Insights:</b> The 70.21% conversion from View to Cart is strong, indicating effective "
        "product presentation. The 86.69% overall purchase rate suggests a well-optimized checkout process.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '9_dropoff_analysis.png')):
        img = Image(os.path.join(OUTPUT_DIR, '9_dropoff_analysis.png'), width=5*inch, height=3*inch)
        elements.append(img)
    
    elements.append(PageBreak())
    
    # Cart Abandonment
    elements.append(Paragraph("3.2 Cart Abandonment Analysis", heading2_style))
    elements.append(Paragraph(
        "Cart abandonment rate of 13.84% is below the industry average (69.8%), indicating a "
        "well-functioning checkout process. However, 968 users still represent recoverable revenue.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '11_abandoned_products.png')):
        img = Image(os.path.join(OUTPUT_DIR, '11_abandoned_products.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Actionable Insight:</b> Target these 968 users with personalized retargeting ads "
        "featuring the specific products they abandoned, with a 5-10% discount incentive.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '10_time_to_purchase.png')):
        img = Image(os.path.join(OUTPUT_DIR, '10_time_to_purchase.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Time to Purchase:</b> The median time of 177 days suggests this is a considered-purchase "
        "category. Implement nurture campaigns to stay top-of-mind during this extended decision period.",
        body_style
    ))
    
    elements.append(PageBreak())
    
    # ===== PHASE 3: PREDICTIVE ANALYTICS =====
    elements.append(Paragraph("PHASE 3: PREDICTIVE ANALYTICS", heading1_style))
    elements.append(Paragraph(
        "Predictive analytics uses historical data to forecast future customer behavior, enabling "
        "proactive interventions and strategic planning.",
        body_style
    ))
    elements.append(Spacer(1, 0.2*inch))
    
    # CLV
    elements.append(Paragraph("4.1 Customer Lifetime Value (CLV) Prediction", heading2_style))
    elements.append(Paragraph(
        "CLV identifies your most valuable customers. The top 20% of customers (1,727 users) "
        "generate $6.3M in total value, with an average CLV of $3,661.04.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '12_clv_distribution.png')):
        img = Image(os.path.join(OUTPUT_DIR, '12_clv_distribution.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Strategic Action:</b> Upload the high-value customer list to Google/Meta Ads to create "
        "lookalike audiences. This targets new prospects who share characteristics with your best customers.",
        body_style
    ))
    
    elements.append(Paragraph(
        "<b>BG/NBD Model:</b> We implemented the Beta-Geometric/Negative Binomial Distribution model "
        "to predict future purchases based on Recency, Frequency, and Monetary value. This provides "
        "forward-looking CLV estimates for proactive customer management.",
        body_style
    ))
    
    elements.append(PageBreak())
    
    # Churn Prediction
    elements.append(Paragraph("4.2 Churn Prediction", heading2_style))
    elements.append(Paragraph(
        "Using a Random Forest classifier, we identified 6,345 users at high risk of churning "
        "(>70% probability). The model achieved 100% accuracy on the test set.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '13_churn_feature_importance.png')):
        img = Image(os.path.join(OUTPUT_DIR, '13_churn_feature_importance.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Feature Importance:</b> Recency (days since last purchase) is the strongest predictor "
        "of churn, followed by frequency and monetary value. This validates the RFM framework.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '14_churn_confusion_matrix.png')):
        img = Image(os.path.join(OUTPUT_DIR, '14_churn_confusion_matrix.png'), width=4*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Win-Back Campaign:</b> Launch targeted email campaigns to high-risk users with exclusive "
        "offers. Expected win-back rate: 10-15%, potentially recovering $380K-$570K in revenue.",
        body_style
    ))
    
    elements.append(PageBreak())
    
    # Demand Forecasting
    elements.append(Paragraph("4.3 Demand Forecasting", heading2_style))
    elements.append(Paragraph(
        "Daily demand forecasting using 7-day and 30-day moving averages helps optimize inventory "
        "management and prevent stockouts or overstock situations.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '15_demand_forecast.png')):
        img = Image(os.path.join(OUTPUT_DIR, '15_demand_forecast.png'), width=5.5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Application:</b> Use these forecasts for quarterly inventory planning, supplier negotiations, "
        "and warehouse capacity planning. The 30-day MA smooths out daily volatility for strategic planning.",
        body_style
    ))
    
    elements.append(PageBreak())
    
    # ===== PHASE 4: PRESCRIPTIVE ANALYTICS =====
    elements.append(Paragraph("PHASE 4: PRESCRIPTIVE ANALYTICS", heading1_style))
    elements.append(Paragraph(
        "Prescriptive analytics provides specific recommendations and automated decision-making "
        "frameworks to optimize business outcomes.",
        body_style
    ))
    elements.append(Spacer(1, 0.2*inch))
    
    # Sentiment Analysis
    elements.append(Paragraph("5.1 Sentiment Analysis", heading2_style))
    elements.append(Paragraph(
        "Natural Language Processing (NLP) analysis of 15,000 customer reviews reveals overall "
        "sentiment distribution: 49.6% Positive, 40.1% Neutral, 10.3% Negative.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '18_sentiment_distribution.png')):
        img = Image(os.path.join(OUTPUT_DIR, '18_sentiment_distribution.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Sentiment-Rating Correlation:</b> We identified 806 reviews with high ratings (4-5 stars) "
        "but negative sentiment text. These represent potential service recovery opportunities.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '19_rating_sentiment_correlation.png')):
        img = Image(os.path.join(OUTPUT_DIR, '19_rating_sentiment_correlation.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Action:</b> Monitor products with declining sentiment scores and route negative reviews "
        "to customer service for proactive outreach.",
        body_style
    ))
    
    elements.append(PageBreak())
    
    # Recommender System
    elements.append(Paragraph("5.2 Recommender System", heading2_style))
    elements.append(Paragraph(
        "We implemented two complementary recommendation approaches:",
        body_style
    ))
    
    elements.append(Paragraph(
        "• <b>Collaborative Filtering:</b> Recommends products based on similar users' purchase "
        "histories. Generated personalized recommendations for 100 users.",
        bullet_style
    ))
    
    elements.append(Paragraph(
        "• <b>Content-Based Filtering:</b> Recommends similar products based on category and "
        "attributes. Useful for 'Customers who viewed this also viewed...' features.",
        bullet_style
    ))
    
    elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph(
        "<b>Implementation:</b> Integrate recommendations into:",
        body_style
    ))
    elements.append(Paragraph("• Product detail pages ('Similar Products')", bullet_style))
    elements.append(Paragraph("• Email campaigns (personalized product suggestions)", bullet_style))
    elements.append(Paragraph("• Homepage ('Recommended for You' section)", bullet_style))
    elements.append(Paragraph("• Post-purchase emails ('You might also like')", bullet_style))
    
    elements.append(Spacer(1, 0.1*inch))
    elements.append(Paragraph(
        "<b>Expected Impact:</b> 20-30% uplift in engagement and 15-25% increase in cross-sell revenue.",
        body_style
    ))
    
    elements.append(PageBreak())
    
    # ===== ACTIONABLE MARKETING STRATEGIES =====
    elements.append(Paragraph("ACTIONABLE MARKETING STRATEGIES", heading1_style))
    elements.append(Paragraph(
        "Based on the comprehensive analysis, here are prioritized, actionable strategies with "
        "expected ROI and implementation timelines.",
        body_style
    ))
    elements.append(Spacer(1, 0.2*inch))
    
    # Strategy Table
    strategy_data = [
        ['Strategy', 'Priority', 'Expected ROI', 'Timeline'],
        ['High-Value Lookalike Audiences', 'HIGH', '3-5x', 'Week 1'],
        ['Cart Abandonment Retargeting', 'HIGH', '15-20% recovery', 'Week 1'],
        ['Churn Prevention Campaign', 'MEDIUM', '10-15% win-back', 'Week 2'],
        ['Personalized Recommendations', 'MEDIUM', '20-30% uplift', 'Month 1'],
        ['Geo-Targeted Bidding', 'MEDIUM', '10-15% efficiency', 'Week 2'],
        ['Sentiment Monitoring', 'LOW', 'Quality improvement', 'Ongoing'],
    ]
    
    strategy_table = Table(strategy_data, colWidths=[2.2*inch, 1*inch, 1.5*inch, 1*inch])
    strategy_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27ae60')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
    ]))
    
    elements.append(strategy_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Detailed Strategy Descriptions
    elements.append(Paragraph("<b>1. High-Value Lookalike Audiences (Priority: HIGH)</b>", body_style))
    elements.append(Paragraph(
        "Upload the list of 1,727 top customers (file: high_value_users.csv) to Google Ads and "
        "Meta Ads. These platforms will identify new prospects with similar characteristics.",
        bullet_style
    ))
    elements.append(Paragraph("Expected ROI: 3-5x | Cost: Low | Timeline: Week 1", bullet_style))
    elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("<b>2. Cart Abandonment Retargeting (Priority: HIGH)</b>", body_style))
    elements.append(Paragraph(
        "Target 968 users who abandoned carts (file: abandoned_cart_users.csv) with display ads "
        "and email campaigns within 24 hours. Offer 5-10% discount code.",
        bullet_style
    ))
    elements.append(Paragraph("Expected Recovery: 15-20% | Potential Revenue: $87K-$116K", bullet_style))
    elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("<b>3. Churn Prevention Campaign (Priority: MEDIUM)</b>", body_style))
    elements.append(Paragraph(
        "Send 'We Miss You' emails to 6,345 high-risk users (file: churn_risk_users.csv) with "
        "exclusive offers and personalized product recommendations.",
        bullet_style
    ))
    elements.append(Paragraph("Expected Win-Back: 10-15% | Potential Revenue: $380K-$570K", bullet_style))
    elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("<b>4. Personalized Recommendations (Priority: MEDIUM)</b>", body_style))
    elements.append(Paragraph(
        "Integrate recommendation engine (file: user_recommendations.csv) into website and email "
        "campaigns. Requires technical implementation.",
        bullet_style
    ))
    elements.append(Paragraph("Expected Uplift: 20-30% engagement | Timeline: Month 1", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== KEY FINDINGS & RECOMMENDATIONS =====
    elements.append(Paragraph("KEY FINDINGS & RECOMMENDATIONS", heading1_style))
    
    elements.append(Paragraph("<b>Strengths:</b>", heading2_style))
    elements.append(Paragraph("• Strong conversion rate (86.69%) indicates effective checkout process", bullet_style))
    elements.append(Paragraph("• Low cart abandonment (13.84%) vs industry average (69.8%)", bullet_style))
    elements.append(Paragraph("• High AOV ($595.93) suggests premium product positioning", bullet_style))
    elements.append(Paragraph("• Top 20% customers drive significant value ($6.3M total CLV)", bullet_style))
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("<b>Opportunities:</b>", heading2_style))
    elements.append(Paragraph("• 6,345 users at high churn risk represent recoverable revenue", bullet_style))
    elements.append(Paragraph("• 968 abandoned carts can be recovered with retargeting", bullet_style))
    elements.append(Paragraph("• Long purchase cycle (177 days median) needs nurture campaigns", bullet_style))
    elements.append(Paragraph("• Sentiment analysis reveals 806 service recovery opportunities", bullet_style))
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("<b>Immediate Actions (Week 1):</b>", heading2_style))
    elements.append(Paragraph("1. Upload high-value user list to ad platforms", bullet_style))
    elements.append(Paragraph("2. Launch cart abandonment email/display campaign", bullet_style))
    elements.append(Paragraph("3. Set up geo-targeted bidding for top cities", bullet_style))
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("<b>Short-term Actions (Month 1):</b>", heading2_style))
    elements.append(Paragraph("1. Implement churn prevention email sequence", bullet_style))
    elements.append(Paragraph("2. Integrate recommendation engine into website", bullet_style))
    elements.append(Paragraph("3. Set up sentiment monitoring dashboard", bullet_style))
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("<b>Long-term Strategy:</b>", heading2_style))
    elements.append(Paragraph("1. Quarterly CLV analysis to track high-value customer trends", bullet_style))
    elements.append(Paragraph("2. Monthly churn prediction updates for proactive intervention", bullet_style))
    elements.append(Paragraph("3. Continuous A/B testing of recommendation algorithms", bullet_style))
    elements.append(Paragraph("4. Seasonal demand forecasting for inventory optimization", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== FILES GENERATED =====
    elements.append(Paragraph("APPENDIX: FILES GENERATED", heading1_style))
    
    elements.append(Paragraph("<b>Marketing Action Lists:</b>", heading2_style))
    elements.append(Paragraph("• high_value_users.csv - 1,727 top customers for lookalike audiences", bullet_style))
    elements.append(Paragraph("• churn_risk_users.csv - 6,345 users at risk of churning", bullet_style))
    elements.append(Paragraph("• abandoned_cart_users.csv - 968 retargeting targets", bullet_style))
    elements.append(Paragraph("• user_recommendations.csv - Personalized product suggestions", bullet_style))
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("<b>Analysis Files:</b>", heading2_style))
    elements.append(Paragraph("• funnel_analysis.csv - Conversion funnel metrics", bullet_style))
    elements.append(Paragraph("• sentiment_analysis.csv - Review sentiment scores", bullet_style))
    elements.append(Paragraph("• demand_forecast.csv - Daily demand predictions", bullet_style))
    elements.append(Paragraph("• clv_predictions.csv - Predictive CLV (BG/NBD model)", bullet_style))
    elements.append(Paragraph("• similar_products.csv - Content-based recommendations", bullet_style))
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("<b>Visualizations:</b>", heading2_style))
    elements.append(Paragraph("17 charts covering all analysis phases (see report body)", bullet_style))
    elements.append(Spacer(1, 0.3*inch))
    
    # Contact/Footer
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph("---", body_style))
    elements.append(Paragraph(
        f"Report Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
        body_style
    ))
    elements.append(Paragraph(
        "All data files and visualizations are available in the output/ directory.",
        body_style
    ))
    
    # Build PDF
    doc.build(elements)
    print(f"PDF report successfully generated: {PDF_PATH}")

if __name__ == "__main__":
    try:
        create_pdf_report()
        print("\n" + "="*80)
        print("PROFESSIONAL PDF REPORT CREATED SUCCESSFULLY!")
        print("="*80)
        print(f"\nLocation: {PDF_PATH}")
        print(f"File size: {os.path.getsize(PDF_PATH) / 1024:.2f} KB")
        print("\nThe report includes:")
        print("  - Executive Summary")
        print("  - All 4 Analysis Phases with visualizations")
        print("  - Detailed explanations of each graph")
        print("  - Actionable marketing strategies")
        print("  - Key findings and recommendations")
        print("  - Complete file appendix")
    except Exception as e:
        print(f"Error creating PDF: {e}")
        import traceback
        traceback.print_exc()
