# E-Commerce Data Analysis & Marketing Strategy

A comprehensive data analysis project that transforms raw e-commerce data into actionable marketing strategies through advanced analytics, predictive modeling, and professional reporting.

## 🖥️ Live Dashboard

An interactive Streamlit dashboard (`app.py`) turns this analysis into something you can explore in 30 seconds — KPIs, revenue trends, customer segments, the conversion funnel, and prescriptive recommendations, all computed from the data in this repo.

**Run it locally:**

```bash
pip install -r requirements.txt
streamlit run app.py
```

**Deploy it (free):** Streamlit Community Cloud → New app → select this repo (`azeemaziiz/ecommerce-data-analysis`), branch `main`, main file `app.py` → Deploy. No live URL exists yet — one is created when the app is deployed from Streamlit Cloud.

## 📊 Project Overview

This project analyzes e-commerce data to deliver:
- **Data-Driven Insights**: Customer segmentation, product performance, and behavioral analytics
- **Predictive Models**: Customer Lifetime Value (CLV), churn prediction, and demand forecasting
- **Strategic Reports**: Media planning and creative planning frameworks
- **Actionable Outputs**: Marketing lists, recommendations, and campaign strategies

## 🎯 Key Features

### Analytics Capabilities
- **Customer Analytics**: Geographic distribution, acquisition trends, high-value segmentation
- **Product Analytics**: Revenue analysis, category performance, price elasticity
- **Behavioral Analytics**: Funnel analysis, cart abandonment, time-to-purchase patterns
- **Sentiment Analysis**: Review sentiment scoring and correlation analysis
- **Predictive Modeling**: CLV prediction, churn risk scoring, demand forecasting

### Professional Reports
- **Media Planning Report**: Data-driven media strategy with channel allocation and targeting recommendations
- **Creative Planning Report**: Comprehensive creative framework with messaging, visual direction, and testing strategies

## 📁 Project Structure

```text
Data Project 1/
├── ecommerce-data/          # Raw data files
├── cleaned_data/            # Processed data files
├── output/                  # Generated reports, visualizations, and CSVs
│   ├── *.png                # Data visualizations
│   ├── *.pdf                # Professional reports
│   ├── *.csv                # Marketing lists and predictions
│   └── *.txt                # Summary reports
├── phase1_exploratory.py    # Exploratory & descriptive analytics
├── phase2_diagnostic.py     # Diagnostic analytics (funnels, abandonment)
├── phase3_predictive.py     # Predictive analytics (CLV, churn)
├── phase4_prescriptive.py   # Prescriptive analytics (recommendations)
├── create_media_plan_report.py      # Media planning PDF generator
├── create_creative_plan_report.py   # Creative planning PDF generator
├── convert_md_to_pdf.py     # Markdown to PDF converter
└── generate_final_report.py # Consolidated report generator
````

## 🚀 Getting Started

### Prerequisites

```bash
pip install reportlab pandas numpy scikit-learn matplotlib seaborn
```

### Running the Analysis

**1. Data Cleaning**

```bash
python data_cleaning.py
```

**2. Run Analysis Phases**

```bash
python phase1_exploratory.py
python phase2_diagnostic.py
python phase3_predictive.py
python phase4_prescriptive.py
```

**3. Generate Reports**

```bash
python generate_final_report.py
python create_media_plan_report.py
python create_creative_plan_report.py
```

## 📈 Key Insights

### Customer Insights

  - **High-Value Customers**: 1,727 users with average CLV of $3,661
  - **Sentiment**: 49.6% positive, 40.1% neutral, 10.3% negative
  - **Cart Abandonment**: 13.84% abandonment rate

### Business Metrics

  - **Average Order Value**: $595.93
  - **Total Orders**: 20,000
  - **Total Revenue**: $11.9M

## 📋 Outputs

### Marketing Lists

  - `high_value_users.csv`: Top 20% customers for lookalike targeting
  - `churn_risk_users.csv`: At-risk customers for retention campaigns
  - `abandoned_cart_users.csv`: Cart abandoners for recovery campaigns
  - `user_recommendations.csv`: Personalized product recommendations

### Visualizations

  - Geographic distribution maps
  - Product performance charts
  - Funnel analysis diagrams
  - Sentiment distribution graphs
  - CLV distribution plots
  - Demand forecasting charts

### Professional Reports

  - **Media\_Planning\_Report.pdf**: Strategic media plan with budget allocation
  - **Creative\_Planning\_Report.pdf**: Comprehensive creative strategy framework
  - **E-Commerce\_Data\_Analysis\_Report.pdf**: Complete data analysis report

## 🎨 Creative Strategy Highlights

The Creative Planning Report includes:

  - **4 Campaign Themes**: Social proof, smart choice, urgency, lifestyle elevation
  - **Channel Guidelines**: Social media, display ads, email marketing
  - **Visual Direction**: Photography style, color palette, typography
  - **Testing Framework**: A/B testing priorities and methodology
  - **Implementation Roadmap**: 12-week rollout plan

## 📊 Media Strategy Highlights

The Media Planning Report features:

  - **Target Segmentation**: Geographic, demographic, and value-based targeting
  - **Channel Strategy**: Acquisition and retargeting tactics
  - **Budget Allocation**: Strategic distribution across channels
  - **Measurement Framework**: KPIs and success metrics

## 🛠️ Technologies Used

  - **Python**: Core analysis and scripting
  - **Pandas**: Data manipulation and analysis
  - **NumPy**: Numerical computations
  - **Scikit-learn**: Machine learning models
  - **Matplotlib/Seaborn**: Data visualization
  - **ReportLab**: PDF report generation

-----

**Note**: This project demonstrates end-to-end data analysis from raw data to actionable marketing strategies and professional deliverables.

```
```
