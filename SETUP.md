# Setup Guide

## Quick Start

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd "Data Project 1"
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Analysis
```bash
# Step 1: Clean the data
python data_cleaning.py

# Step 2: Run analysis phases
python phase1_exploratory.py
python phase2_diagnostic.py
python phase3_predictive.py
python phase4_prescriptive.py

# Step 3: Generate reports
python generate_final_report.py
python create_media_plan_report.py
python create_creative_plan_report.py
```

## Output Files

All outputs will be generated in the `output/` directory:
- **PDF Reports**: Professional marketing strategy documents
- **CSV Files**: Marketing lists and predictions
- **PNG Files**: Data visualizations
- **TXT Files**: Summary reports

## Customization

### Modify Analysis Parameters
Edit the respective phase files to adjust:
- Customer segmentation thresholds
- Predictive model parameters
- Visualization styles
- Report content

### Generate Custom Reports
Use the report generation scripts as templates to create custom reports tailored to your needs.

## Troubleshooting

### Missing Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Data File Issues
Ensure the `ecommerce-data/` directory contains the required CSV files:
- `users.csv`
- `products.csv`
- `orders.csv`
- `reviews.csv`
- etc.

## Support

For issues or questions, please open an issue on GitHub.
