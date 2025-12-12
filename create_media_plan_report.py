from reportlab.lib.pagesizes import letter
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
PDF_PATH = os.path.join(OUTPUT_DIR, 'Media_Planning_Report.pdf')

def create_media_plan_report():
    """Create a professional Media Planning PDF report"""
    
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
        fontSize=26,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#7f8c8d'),
        spaceAfter=40,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#2980b9'),
        spaceAfter=16,
        spaceBefore=24,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        textColor=colors.HexColor('#333333'),
        spaceAfter=12,
        alignment=TA_JUSTIFY,
        leading=15
    )
    
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['BodyText'],
        fontSize=11,
        textColor=colors.HexColor('#333333'),
        leftIndent=20,
        spaceAfter=8,
        leading=15
    )
    
    # ===== COVER PAGE =====
    elements.append(Spacer(1, 2*inch))
    elements.append(Paragraph("STRATEGIC MEDIA PLAN", title_style))
    elements.append(Paragraph("FY 2026 Strategy & Allocation", subtitle_style))
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph(f"Prepared Date: {datetime.now().strftime('%B %d, %Y')}", ParagraphStyle('Date', parent=body_style, alignment=TA_CENTER)))
    elements.append(Spacer(1, 2*inch))
    
    # Executive Summary Box
    summary_data = [
        ['MEDIA OBJECTIVES SNAPSHOT', ''],
        ['Primary Goal', 'Maximize ROAS & CLV'],
        ['Target Audience', 'High-Value & Lookalikes'],
        ['Key Channels', 'Search, Social, Email'],
        ['Budget Focus', 'Acquisition (60%), Retention (40%)'],
    ]
    
    summary_table = Table(summary_data, colWidths=[2.5*inch, 3*inch])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ecf0f1')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('PADDING', (0, 0), (-1, -1), 10),
    ]))
    
    elements.append(summary_table)
    elements.append(PageBreak())
    
    # ===== 1. EXECUTIVE SUMMARY =====
    elements.append(Paragraph("1. EXECUTIVE SUMMARY", heading1_style))
    elements.append(Paragraph(
        "This media plan leverages advanced data analytics to optimize marketing investment. "
        "By focusing on high-CLV customer segments and addressing specific friction points like "
        "cart abandonment, we aim to increase overall profitability while scaling user acquisition.",
        body_style
    ))
    elements.append(Paragraph(
        "<b>Key Strategic Pillars:</b>", body_style
    ))
    elements.append(Paragraph("• <b>Precision Targeting:</b> Utilizing Lookalike audiences modeled from top 20% CLV customers.", bullet_style))
    elements.append(Paragraph("• <b>Lifecycle Marketing:</b> Automated flows for cart recovery and churn prevention.", bullet_style))
    elements.append(Paragraph("• <b>Data-Driven Creative:</b> Messaging aligned with sentiment analysis and product performance.", bullet_style))
    
    elements.append(Spacer(1, 0.2*inch))
    
    # ===== 2. TARGET AUDIENCE & SEGMENTATION =====
    elements.append(Paragraph("2. TARGET AUDIENCE & SEGMENTATION", heading1_style))
    
    # Geographic
    elements.append(Paragraph("2.1 Geographic Focus", heading2_style))
    elements.append(Paragraph(
        "<b>Strategy:</b> Implement tiered bidding strategies. Tier 1 cities (highest density) "
        "receive 1.5x bid modifiers. Tier 2 cities receive 1.0x bids. Exclude or lower bids for "
        "low-performing regions to conserve budget.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '1_geo_distribution.png')):
        img = Image(os.path.join(OUTPUT_DIR, '1_geo_distribution.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
        
    # Demographic
    elements.append(Paragraph("2.2 Demographic Profile", heading2_style))
    elements.append(Paragraph(
        "<b>Gender Split:</b> Use the gender distribution data to tailor ad creative and copy. "
        "Ensure representation in imagery matches the user base composition.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '3_gender_split.png')):
        img = Image(os.path.join(OUTPUT_DIR, '3_gender_split.png'), width=4*inch, height=3*inch)
        elements.append(img)
    
    elements.append(PageBreak())
    
    # High Value
    elements.append(Paragraph("2.3 High-Value Segments (The 'Whales')", heading2_style))
    elements.append(Paragraph(
        "We have identified 1,727 users who represent the top 20% of customer value. "
        "These users generate an average CLV of $3,661.",
        body_style
    ))
    elements.append(Paragraph(
        "<b>Action Plan:</b>", body_style
    ))
    elements.append(Paragraph("1. <b>Lookalike Audiences:</b> Create 1%, 3%, and 5% LALs on Meta/Google.", bullet_style))
    elements.append(Paragraph("2. <b>Exclusion:</b> Exclude current high-value users from acquisition campaigns to prevent wasted spend.", bullet_style))
    elements.append(Paragraph("3. <b>VIP Treatment:</b> Target existing high-value users with 'Early Access' and 'Exclusive' offers via email.", bullet_style))

    if os.path.exists(os.path.join(OUTPUT_DIR, '12_clv_distribution.png')):
        img = Image(os.path.join(OUTPUT_DIR, '12_clv_distribution.png'), width=5*inch, height=3*inch)
        elements.append(img)

    elements.append(PageBreak())

    # ===== 3. CHANNEL STRATEGY =====
    elements.append(Paragraph("3. CHANNEL STRATEGY", heading1_style))
    
    # Acquisition
    elements.append(Paragraph("3.1 Acquisition (Prospecting)", heading2_style))
    elements.append(Paragraph(
        "<b>Objective:</b> Drive new qualified traffic to top-performing product pages.",
        body_style
    ))
    elements.append(Paragraph(
        "<b>Top Products Focus:</b> Allocate 70% of prospecting budget to the top 5 revenue-generating products. "
        "These have proven market fit and conversion potential.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '4_top_products_revenue.png')):
        img = Image(os.path.join(OUTPUT_DIR, '4_top_products_revenue.png'), width=5*inch, height=3.5*inch)
        elements.append(img)
        
    # Retargeting
    elements.append(Paragraph("3.2 Retargeting (Bottom Funnel)", heading2_style))
    elements.append(Paragraph(
        "<b>Objective:</b> Recover abandoned carts and convert high-intent viewers.",
        body_style
    ))
    elements.append(Paragraph(
        "<b>Cart Abandonment:</b> 13.84% of carts are abandoned. This is our 'low hanging fruit'.",
        body_style
    ))
    elements.append(Paragraph(
        "<b>Tactics:</b>", body_style
    ))
    elements.append(Paragraph("• <b>Dynamic Product Ads (DPA):</b> Show exact abandoned products on Social/Display.", bullet_style))
    elements.append(Paragraph("• <b>Email Sequence:</b> 1hr reminder -> 24hr incentive (5% off) -> 48hr urgency.", bullet_style))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '11_abandoned_products.png')):
        img = Image(os.path.join(OUTPUT_DIR, '11_abandoned_products.png'), width=5*inch, height=3*inch)
        elements.append(img)

    elements.append(PageBreak())

    # ===== 4. BUDGET & SCHEDULING =====
    elements.append(Paragraph("4. BUDGET & SCHEDULING", heading1_style))
    
    elements.append(Paragraph("4.1 Seasonality & Pacing", heading2_style))
    elements.append(Paragraph(
        "Analysis of daily sales trends and demand forecasting allows us to pace budget dynamically. "
        "We should increase spend during predicted peak periods to capture maximum demand.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '15_demand_forecast.png')):
        img = Image(os.path.join(OUTPUT_DIR, '15_demand_forecast.png'), width=5.5*inch, height=3*inch)
        elements.append(img)
        
    elements.append(Paragraph("4.2 Proposed Budget Allocation", heading2_style))
    
    budget_data = [
        ['Channel / Stage', 'Allocation', 'Role', 'Key Metric'],
        ['Paid Search (Brand)', '15%', 'Protection', 'ROAS'],
        ['Paid Search (Non-Brand)', '25%', 'Acquisition', 'CPA'],
        ['Paid Social (Prospecting)', '30%', 'Acquisition', 'CAC'],
        ['Paid Social (Retargeting)', '20%', 'Conversion', 'ROAS'],
        ['Email / SMS', '10%', 'Retention', 'LTV'],
    ]
    
    budget_table = Table(budget_data, colWidths=[2*inch, 1*inch, 1.5*inch, 1.5*inch])
    budget_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2980b9')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ecf0f1')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
    ]))
    
    elements.append(budget_table)
    
    elements.append(PageBreak())

    # ===== 5. CONTENT & CREATIVE STRATEGY =====
    elements.append(Paragraph("5. CONTENT & CREATIVE STRATEGY", heading1_style))
    
    elements.append(Paragraph("5.1 Sentiment-Led Messaging", heading2_style))
    elements.append(Paragraph(
        "Our sentiment analysis shows a strong positive sentiment (49.6%). We should leverage "
        "positive reviews in ad copy to build social proof.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '18_sentiment_distribution.png')):
        img = Image(os.path.join(OUTPUT_DIR, '18_sentiment_distribution.png'), width=5*inch, height=3*inch)
        elements.append(img)
        
    elements.append(Paragraph(
        "<b>Creative Themes:</b>", body_style
    ))
    elements.append(Paragraph("• <b>'Loved by Thousands':</b> Highlight the volume of positive feedback.", bullet_style))
    elements.append(Paragraph("• <b>User Generated Content (UGC):</b> Feature real photos from reviews.", bullet_style))
    elements.append(Paragraph("• <b>Address Pain Points:</b> Use negative sentiment insights to proactively address concerns in FAQ/Copy (e.g., sizing, shipping times).", bullet_style))

    elements.append(Spacer(1, 0.3*inch))
    
    # ===== 6. MEASUREMENT FRAMEWORK =====
    elements.append(Paragraph("6. MEASUREMENT FRAMEWORK", heading1_style))
    
    kpi_data = [
        ['Objective', 'Primary KPI', 'Secondary KPI', 'Target'],
        ['Acquisition', 'CAC', 'New Users', '< $45'],
        ['Retargeting', 'ROAS', 'Conv. Rate', '4.0x'],
        ['Retention', 'LTV', 'Repeat Rate', '+15% YoY'],
        ['Brand', 'CPM', 'Share of Voice', 'N/A'],
    ]
    
    kpi_table = Table(kpi_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8e44ad')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f4ecf7')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
    ]))
    
    elements.append(kpi_table)
    
    # Footer
    elements.append(Spacer(1, 1*inch))
    elements.append(Paragraph("--- End of Media Plan ---", ParagraphStyle('Footer', parent=body_style, alignment=TA_CENTER, textColor=colors.grey)))

    # Build PDF
    doc.build(elements)
    print(f"Media Planning PDF report successfully generated: {PDF_PATH}")

if __name__ == "__main__":
    try:
        create_media_plan_report()
        print("\n" + "="*80)
        print("MEDIA PLANNING REPORT CREATED SUCCESSFULLY!")
        print("="*80)
        print(f"\nLocation: {PDF_PATH}")
        print(f"File size: {os.path.getsize(PDF_PATH) / 1024:.2f} KB")
    except Exception as e:
        print(f"Error creating PDF: {e}")
        import traceback
        traceback.print_exc()
