from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
import os

# Paths
OUTPUT_DIR = 'output'
PDF_PATH = os.path.join(OUTPUT_DIR, 'Creative_Planning_Report.pdf')

def create_creative_plan_report():
    """Create a comprehensive Creative Planning PDF report"""
    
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
        fontSize=28,
        textColor=colors.HexColor('#1a1a1a'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#666666'),
        spaceAfter=40,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=20,
        textColor=colors.HexColor('#e74c3c'),
        spaceAfter=16,
        spaceBefore=24,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading3_style = ParagraphStyle(
        'CustomHeading3',
        parent=styles['Heading3'],
        fontSize=13,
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
        leading=16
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
    
    quote_style = ParagraphStyle(
        'Quote',
        parent=styles['BodyText'],
        fontSize=12,
        textColor=colors.HexColor('#555555'),
        leftIndent=30,
        rightIndent=30,
        spaceAfter=16,
        spaceBefore=16,
        alignment=TA_CENTER,
        fontName='Helvetica-Oblique'
    )
    
    # ===== COVER PAGE =====
    elements.append(Spacer(1, 1.5*inch))
    elements.append(Paragraph("CREATIVE PLANNING REPORT", title_style))
    elements.append(Paragraph("Data-Driven Creative Strategy Framework", subtitle_style))
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph(f"Prepared: {datetime.now().strftime('%B %d, %Y')}", ParagraphStyle('Date', parent=body_style, alignment=TA_CENTER)))
    elements.append(Spacer(1, 0.3*inch))
    elements.append(Paragraph("Senior Creative Planner | 10+ Years Experience", ParagraphStyle('Author', parent=body_style, alignment=TA_CENTER, textColor=colors.HexColor('#999999'))))
    
    elements.append(Spacer(1, 1.5*inch))
    
    # Executive Summary Box
    summary_data = [
        ['CREATIVE VISION SNAPSHOT', ''],
        ['Strategic Focus', 'Emotion-Driven Conversion'],
        ['Core Insight', 'Leverage Social Proof \u0026 Urgency'],
        ['Primary Channels', 'Social, Display, Email'],
        ['Creative Pillars', 'Authenticity, Aspiration, Action'],
    ]
    
    summary_table = Table(summary_data, colWidths=[2.5*inch, 3*inch])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e74c3c')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#fef5e7')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('PADDING', (0, 0), (-1, -1), 10),
    ]))
    
    elements.append(summary_table)
    elements.append(PageBreak())
    
    # ===== 1. EXECUTIVE SUMMARY =====
    elements.append(Paragraph("1. EXECUTIVE SUMMARY", heading1_style))
    elements.append(Paragraph(
        "In today's hyper-competitive e-commerce landscape, creative excellence is not just about beautiful "
        "visuals—it's about strategic storytelling that drives measurable business outcomes. This creative "
        "planning report synthesizes deep data insights with proven creative principles to deliver a "
        "comprehensive framework for maximizing campaign performance.",
        body_style
    ))
    
    elements.append(Paragraph(
        "<b>The Creative Challenge:</b> How do we transform data insights into compelling narratives that "
        "resonate emotionally while driving conversion? Our approach bridges the gap between analytics and "
        "artistry, ensuring every creative decision is both strategically sound and emotionally powerful.",
        body_style
    ))
    
    elements.append(Paragraph(
        "<b>Key Creative Objectives:</b>", body_style
    ))
    elements.append(Paragraph("• <b>Build Trust at Scale:</b> Leverage 49.6% positive sentiment to create social proof-driven campaigns", bullet_style))
    elements.append(Paragraph("• <b>Combat Cart Abandonment:</b> Deploy urgency and FOMO tactics to recover 13.84% abandoned carts", bullet_style))
    elements.append(Paragraph("• <b>Elevate Brand Perception:</b> Position products as premium solutions for high-CLV segments", bullet_style))
    elements.append(Paragraph("• <b>Personalize at Scale:</b> Create modular creative systems that adapt to audience segments", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== 2. DATA-DRIVEN INSIGHTS =====
    elements.append(Paragraph("2. DATA-DRIVEN INSIGHTS", heading1_style))
    
    elements.append(Paragraph("2.1 Customer Sentiment Analysis", heading2_style))
    elements.append(Paragraph(
        "Our sentiment analysis reveals a <b>predominantly positive brand perception</b> (49.6% positive, "
        "40.1% neutral, 10.3% negative). This is a goldmine for creative development.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '18_sentiment_distribution.png')):
        img = Image(os.path.join(OUTPUT_DIR, '18_sentiment_distribution.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("<b>Creative Implications:</b>", body_style))
    elements.append(Paragraph("• <b>User-Generated Content (UGC):</b> Feature real customer reviews and photos prominently", bullet_style))
    elements.append(Paragraph("• <b>Testimonial-Driven Ads:</b> Create carousel ads showcasing authentic 5-star reviews", bullet_style))
    elements.append(Paragraph("• <b>Address Objections:</b> Proactively tackle the 10.3% negative sentiment in FAQ-style content", bullet_style))
    
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("2.2 High-Value Customer Profiles", heading2_style))
    elements.append(Paragraph(
        "We've identified <b>1,727 high-value customers</b> with an average CLV of <b>$3,661</b>. "
        "Understanding what drives these customers is critical for creative development.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '12_clv_distribution.png')):
        img = Image(os.path.join(OUTPUT_DIR, '12_clv_distribution.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("<b>Creative Strategy for High-Value Segments:</b>", body_style))
    elements.append(Paragraph("• <b>Premium Positioning:</b> Elevated aesthetics, sophisticated copy, luxury cues", bullet_style))
    elements.append(Paragraph("• <b>Exclusivity Messaging:</b> 'VIP Access', 'Limited Edition', 'Curated for You'", bullet_style))
    elements.append(Paragraph("• <b>Lifestyle Aspiration:</b> Show the aspirational lifestyle these products enable", bullet_style))
    
    elements.append(PageBreak())
    
    elements.append(Paragraph("2.3 Cart Abandonment Behavior", heading2_style))
    elements.append(Paragraph(
        "With <b>13.84% cart abandonment</b>, we have a significant opportunity to recover revenue through "
        "strategic creative interventions.",
        body_style
    ))
    
    if os.path.exists(os.path.join(OUTPUT_DIR, '11_abandoned_products.png')):
        img = Image(os.path.join(OUTPUT_DIR, '11_abandoned_products.png'), width=5*inch, height=3*inch)
        elements.append(img)
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Paragraph("<b>Cart Recovery Creative Tactics:</b>", body_style))
    elements.append(Paragraph("• <b>Dynamic Product Reminders:</b> Show exact abandoned items with compelling visuals", bullet_style))
    elements.append(Paragraph("• <b>Urgency Messaging:</b> 'Almost Sold Out', 'Price Increases Soon', 'Your Cart Expires in 2 Hours'", bullet_style))
    elements.append(Paragraph("• <b>Incentive Offers:</b> '5% Off If You Complete Now' with countdown timers", bullet_style))
    elements.append(Paragraph("• <b>Social Proof:</b> 'X people bought this today' to create FOMO", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== 3. BRAND POSITIONING \u0026 MESSAGING =====
    elements.append(Paragraph("3. BRAND POSITIONING \u0026 MESSAGING", heading1_style))
    
    elements.append(Paragraph("3.1 Core Messaging Framework", heading2_style))
    
    messaging_data = [
        ['Message Pillar', 'Core Message', 'Proof Point', 'Emotional Trigger'],
        ['Quality', 'Premium products that last', '49.6% positive reviews', 'Pride of ownership'],
        ['Trust', 'Loved by thousands', '15,000+ verified reviews', 'Confidence \u0026 security'],
        ['Value', 'Investment, not expense', 'High repeat purchase rate', 'Smart decision-making'],
        ['Urgency', 'Don\'t miss out', 'Limited stock alerts', 'FOMO \u0026 scarcity'],
    ]
    
    messaging_table = Table(messaging_data, colWidths=[1.3*inch, 1.5*inch, 1.5*inch, 1.7*inch])
    messaging_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ecf0f1')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    
    elements.append(messaging_table)
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("3.2 Tone of Voice Guidelines", heading2_style))
    elements.append(Paragraph("• <b>Confident, Not Arrogant:</b> We know our products are excellent, but we let customers tell the story", bullet_style))
    elements.append(Paragraph("• <b>Aspirational, Not Exclusive:</b> Premium positioning that's accessible and welcoming", bullet_style))
    elements.append(Paragraph("• <b>Urgent, Not Pushy:</b> Create FOMO through scarcity, not aggressive sales tactics", bullet_style))
    elements.append(Paragraph("• <b>Human, Not Corporate:</b> Conversational language that builds genuine connections", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== 4. CREATIVE STRATEGY FRAMEWORK =====
    elements.append(Paragraph("4. CREATIVE STRATEGY FRAMEWORK", heading1_style))
    
    elements.append(Paragraph("4.1 Campaign Themes \u0026 Content Pillars", heading2_style))
    
    elements.append(Paragraph("<b>Theme 1: 'Loved by Thousands'</b>", heading3_style))
    elements.append(Paragraph(
        "<i>Objective:</i> Build trust through social proof and authentic customer stories.",
        body_style
    ))
    elements.append(Paragraph("• Showcase real customer photos and testimonials", bullet_style))
    elements.append(Paragraph("• Create 'Customer Spotlight' video series", bullet_style))
    elements.append(Paragraph("• Display aggregate ratings prominently (4.5+ stars)", bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("<b>Theme 2: 'The Smart Choice'</b>", heading3_style))
    elements.append(Paragraph(
        "<i>Objective:</i> Position products as intelligent investments for discerning customers.",
        body_style
    ))
    elements.append(Paragraph("• Highlight quality materials and craftsmanship", bullet_style))
    elements.append(Paragraph("• Show cost-per-use calculations vs. cheaper alternatives", bullet_style))
    elements.append(Paragraph("• Feature expert endorsements and awards", bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("<b>Theme 3: 'Don't Miss Out'</b>", heading3_style))
    elements.append(Paragraph(
        "<i>Objective:</i> Drive urgency and combat cart abandonment through scarcity messaging.",
        body_style
    ))
    elements.append(Paragraph("• Real-time stock counters ('Only 3 left!')", bullet_style))
    elements.append(Paragraph("• Flash sales with countdown timers", bullet_style))
    elements.append(Paragraph("• 'Back in stock' alerts for popular items", bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("<b>Theme 4: 'Your Style, Elevated'</b>", heading3_style))
    elements.append(Paragraph(
        "<i>Objective:</i> Appeal to high-value customers with aspirational lifestyle content.",
        body_style
    ))
    elements.append(Paragraph("• Curated lookbooks and style guides", bullet_style))
    elements.append(Paragraph("• Influencer partnerships showcasing premium lifestyle", bullet_style))
    elements.append(Paragraph("• Behind-the-scenes content on product development", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== 5. CHANNEL-SPECIFIC CREATIVE GUIDELINES =====
    elements.append(Paragraph("5. CHANNEL-SPECIFIC CREATIVE GUIDELINES", heading1_style))
    
    elements.append(Paragraph("5.1 Paid Social (Meta/Instagram)", heading2_style))
    
    social_specs = [
        ['Format', 'Specifications', 'Creative Approach'],
        ['Feed Image', '1080x1080px\n1:1 ratio', 'Lifestyle shots with products in use\nBold text overlays with key benefits'],
        ['Stories', '1080x1920px\n9:16 ratio', 'UGC-style content\nSwipe-up CTAs with urgency'],
        ['Carousel', '1080x1080px\n2-10 cards', 'Product features breakdown\nBefore/after transformations'],
        ['Video', '15-30 sec\nSquare or vertical', 'Customer testimonials\nProduct demos with captions'],
    ]
    
    social_table = Table(social_specs, colWidths=[1.5*inch, 2*inch, 2.5*inch])
    social_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ebf5fb')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    
    elements.append(social_table)
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("5.2 Display \u0026 Retargeting", heading2_style))
    elements.append(Paragraph(
        "<b>Dynamic Product Ads (DPA):</b> Show exact products viewed/abandoned with personalized messaging",
        body_style
    ))
    elements.append(Paragraph("• Clean product shots on white background", bullet_style))
    elements.append(Paragraph("• Price + discount badge prominently displayed", bullet_style))
    elements.append(Paragraph("• Urgency copy: 'Still interested?' or 'Complete your purchase'", bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph(
        "<b>Static Display Banners:</b> Brand awareness and consideration campaigns",
        body_style
    ))
    elements.append(Paragraph("• Hero product imagery with lifestyle context", bullet_style))
    elements.append(Paragraph("• Clear value proposition in headline", bullet_style))
    elements.append(Paragraph("• Strong CTA button ('Shop Now', 'Discover More')", bullet_style))
    
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("5.3 Email Marketing", heading2_style))
    
    email_data = [
        ['Email Type', 'Subject Line Strategy', 'Creative Elements'],
        ['Welcome Series', 'Warm, inviting\n"Welcome to [Brand]"', 'Brand story\nBest sellers\nFirst-purchase discount'],
        ['Cart Abandonment', 'Urgency-driven\n"You left something behind"', 'Product images\nScarcity messaging\n5% incentive'],
        ['Win-Back', 'Emotional reconnection\n"We miss you"', 'New arrivals\nExclusive offer\nCustomer testimonials'],
        ['VIP/High-CLV', 'Exclusive tone\n"Early access for you"', 'Premium imagery\nLimited editions\nPersonal touch'],
    ]
    
    email_table = Table(email_data, colWidths=[1.5*inch, 2*inch, 2.5*inch])
    email_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#9b59b6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f4ecf7')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    
    elements.append(email_table)
    
    elements.append(PageBreak())
    
    # ===== 6. VISUAL DIRECTION =====
    elements.append(Paragraph("6. VISUAL DIRECTION \u0026 DESIGN PRINCIPLES", heading1_style))
    
    elements.append(Paragraph("6.1 Photography Style", heading2_style))
    elements.append(Paragraph("• <b>Lifestyle Over Studio:</b> 70% lifestyle shots showing products in authentic contexts", bullet_style))
    elements.append(Paragraph("• <b>Natural Lighting:</b> Bright, airy, aspirational—avoid overly staged or dark imagery", bullet_style))
    elements.append(Paragraph("• <b>Diverse Representation:</b> Reflect our customer base across age, gender, ethnicity", bullet_style))
    elements.append(Paragraph("• <b>Close-Up Details:</b> Showcase quality through texture and craftsmanship shots", bullet_style))
    
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("6.2 Color Palette", heading2_style))
    
    color_data = [
        ['Color', 'Hex Code', 'Usage', 'Psychology'],
        ['Primary Brand', '#2c3e50', 'Headlines, CTAs', 'Trust, stability'],
        ['Accent Red', '#e74c3c', 'Urgency, sales', 'Energy, action'],
        ['Accent Gold', '#f39c12', 'Premium, VIP', 'Luxury, value'],
        ['Neutral Light', '#ecf0f1', 'Backgrounds', 'Clean, modern'],
        ['Success Green', '#27ae60', 'Social proof', 'Positive, growth'],
    ]
    
    color_table = Table(color_data, colWidths=[1.3*inch, 1.2*inch, 1.5*inch, 2*inch])
    color_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f8f9fa')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    
    elements.append(color_table)
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("6.3 Typography", heading2_style))
    elements.append(Paragraph("• <b>Headlines:</b> Bold, sans-serif (Helvetica Bold, Montserrat Bold) for impact", bullet_style))
    elements.append(Paragraph("• <b>Body Copy:</b> Clean, readable sans-serif (Helvetica, Open Sans) for clarity", bullet_style))
    elements.append(Paragraph("• <b>Accent Text:</b> Serif fonts (Georgia, Playfair) for premium positioning", bullet_style))
    elements.append(Paragraph("• <b>Hierarchy:</b> Clear size differentiation—headlines 2-3x larger than body", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== 7. CONTENT CALENDAR \u0026 THEMES =====
    elements.append(Paragraph("7. CONTENT CALENDAR \u0026 SEASONAL THEMES", heading1_style))
    
    elements.append(Paragraph("7.1 Quarterly Creative Themes", heading2_style))
    
    calendar_data = [
        ['Quarter', 'Theme', 'Key Messages', 'Creative Focus'],
        ['Q1\nJan-Mar', 'New Year,\nNew You', 'Fresh starts\nSelf-improvement', 'Aspirational lifestyle\nTransformation stories'],
        ['Q2\nApr-Jun', 'Spring\nRefresh', 'Renewal\nOutdoor living', 'Bright colors\nNature settings'],
        ['Q3\nJul-Sep', 'Summer\nEssentials', 'Travel\nAdventure', 'Vacation vibes\nActive lifestyle'],
        ['Q4\nOct-Dec', 'Holiday\nGifting', 'Generosity\nCelebration', 'Gift guides\nFestive imagery'],
    ]
    
    calendar_table = Table(calendar_data, colWidths=[1*inch, 1.5*inch, 1.5*inch, 2*inch])
    calendar_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#16a085')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#e8f8f5')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    
    elements.append(calendar_table)
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("7.2 Evergreen Content Pillars", heading2_style))
    elements.append(Paragraph("• <b>Product Education:</b> How-to guides, styling tips, care instructions", bullet_style))
    elements.append(Paragraph("• <b>Customer Stories:</b> Testimonials, reviews, UGC features", bullet_style))
    elements.append(Paragraph("• <b>Brand Values:</b> Sustainability, craftsmanship, community", bullet_style))
    elements.append(Paragraph("• <b>Trend Reports:</b> Industry insights, style forecasts, expert opinions", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== 8. CREATIVE TESTING FRAMEWORK =====
    elements.append(Paragraph("8. CREATIVE TESTING \u0026 OPTIMIZATION", heading1_style))
    
    elements.append(Paragraph("8.1 A/B Testing Priorities", heading2_style))
    
    testing_data = [
        ['Test Element', 'Variant A', 'Variant B', 'Success Metric'],
        ['Headline', 'Feature-focused\n"Premium Quality"', 'Benefit-focused\n"Elevate Your Style"', 'CTR'],
        ['CTA Button', 'Shop Now', 'Discover More', 'Conversion Rate'],
        ['Social Proof', 'Star ratings', 'Customer count\n"Loved by 10K+"', 'Trust \u0026 CTR'],
        ['Urgency', 'Limited stock', 'Time-based\n"Sale ends tonight"', 'Conversion Rate'],
        ['Imagery', 'Lifestyle shot', 'Product close-up', 'Engagement'],
    ]
    
    testing_table = Table(testing_data, colWidths=[1.3*inch, 1.5*inch, 1.5*inch, 1.7*inch])
    testing_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e67e22')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#fef5e7')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    
    elements.append(testing_table)
    elements.append(Spacer(1, 0.2*inch))
    
    elements.append(Paragraph("8.2 Testing Methodology", heading2_style))
    elements.append(Paragraph("• <b>Sample Size:</b> Minimum 1,000 impressions per variant before declaring winner", bullet_style))
    elements.append(Paragraph("• <b>Duration:</b> Run tests for 7-14 days to account for day-of-week variations", bullet_style))
    elements.append(Paragraph("• <b>Statistical Significance:</b> Require 95% confidence level before scaling winners", bullet_style))
    elements.append(Paragraph("• <b>Iteration:</b> Implement winning variants, then test new elements continuously", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== 9. SUCCESS METRICS =====
    elements.append(Paragraph("9. CREATIVE PERFORMANCE METRICS", heading1_style))
    
    elements.append(Paragraph("9.1 Key Performance Indicators", heading2_style))
    
    kpi_data = [
        ['Metric', 'Target', 'Measurement Method', 'Optimization Action'],
        ['Click-Through Rate (CTR)', '\u003e2.5%', 'Ad platform analytics', 'Test new headlines/imagery'],
        ['Engagement Rate', '\u003e5%', 'Social media insights', 'Adjust content format'],
        ['Video Completion Rate', '\u003e50%', 'Video analytics', 'Shorten length, hook earlier'],
        ['Conversion Rate', '\u003e3%', 'Landing page analytics', 'Improve CTA clarity'],
        ['Cost Per Acquisition (CPA)', '\u003c$45', 'Ad spend / conversions', 'Refine targeting \u0026 creative'],
        ['Return on Ad Spend (ROAS)', '\u003e4.0x', 'Revenue / ad spend', 'Scale winning creatives'],
    ]
    
    kpi_table = Table(kpi_data, colWidths=[1.5*inch, 0.8*inch, 1.7*inch, 2*inch])
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8e44ad')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f4ecf7')),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    
    elements.append(kpi_table)
    elements.append(Spacer(1, 0.3*inch))
    
    elements.append(Paragraph("9.2 Creative Health Dashboard", heading2_style))
    elements.append(Paragraph(
        "Establish a weekly creative performance review to monitor:",
        body_style
    ))
    elements.append(Paragraph("• <b>Creative Fatigue:</b> Track frequency/reach to identify when assets need refreshing", bullet_style))
    elements.append(Paragraph("• <b>Format Performance:</b> Compare video vs. static vs. carousel effectiveness", bullet_style))
    elements.append(Paragraph("• <b>Message Resonance:</b> Analyze which themes drive highest engagement", bullet_style))
    elements.append(Paragraph("• <b>Audience Segmentation:</b> Identify which creatives work best for each segment", bullet_style))
    
    elements.append(PageBreak())
    
    # ===== 10. IMPLEMENTATION ROADMAP =====
    elements.append(Paragraph("10. IMPLEMENTATION ROADMAP", heading1_style))
    
    elements.append(Paragraph("10.1 Phase 1: Foundation (Weeks 1-2)", heading2_style))
    elements.append(Paragraph("• Finalize brand guidelines and creative templates", bullet_style))
    elements.append(Paragraph("• Conduct creative photoshoot for hero products", bullet_style))
    elements.append(Paragraph("• Collect and organize UGC from high-sentiment customers", bullet_style))
    elements.append(Paragraph("• Set up A/B testing framework in ad platforms", bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("10.2 Phase 2: Launch (Weeks 3-4)", heading2_style))
    elements.append(Paragraph("• Deploy 'Loved by Thousands' social proof campaign", bullet_style))
    elements.append(Paragraph("• Launch cart abandonment email sequence with urgency creative", bullet_style))
    elements.append(Paragraph("• Activate DPA retargeting with personalized messaging", bullet_style))
    elements.append(Paragraph("• Begin A/B testing on headline and CTA variations", bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("10.3 Phase 3: Optimize (Weeks 5-8)", heading2_style))
    elements.append(Paragraph("• Analyze first-month performance data", bullet_style))
    elements.append(Paragraph("• Scale winning creative variants", bullet_style))
    elements.append(Paragraph("• Develop premium campaign for high-CLV segments", bullet_style))
    elements.append(Paragraph("• Refresh underperforming assets based on insights", bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("10.4 Phase 4: Scale (Weeks 9-12)", heading2_style))
    elements.append(Paragraph("• Expand to additional channels (TikTok, Pinterest)", bullet_style))
    elements.append(Paragraph("• Launch seasonal campaign aligned with Q1 theme", bullet_style))
    elements.append(Paragraph("• Develop video content series (testimonials, how-tos)", bullet_style))
    elements.append(Paragraph("• Establish ongoing creative production workflow", bullet_style))
    
    elements.append(Spacer(1, 0.5*inch))
    
    # ===== CLOSING =====
    elements.append(Paragraph(
        "\"Great creative is the intersection of data-driven insight and human emotion. "
        "This framework ensures we honor both.\"",
        quote_style
    ))
    
    elements.append(Spacer(1, 0.5*inch))
    
    # Footer
    elements.append(Paragraph("--- End of Creative Planning Report ---", ParagraphStyle('Footer', parent=body_style, alignment=TA_CENTER, textColor=colors.grey)))

    # Build PDF
    doc.build(elements)
    print(f"Creative Planning PDF report successfully generated: {PDF_PATH}")

if __name__ == "__main__":
    try:
        create_creative_plan_report()
        print("\n" + "="*80)
        print("CREATIVE PLANNING REPORT CREATED SUCCESSFULLY!")
        print("="*80)
        print(f"\nLocation: {PDF_PATH}")
        print(f"File size: {os.path.getsize(PDF_PATH) / 1024:.2f} KB")
    except Exception as e:
        print(f"Error creating PDF: {e}")
        import traceback
        traceback.print_exc()
