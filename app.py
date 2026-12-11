"""E-Commerce Data Analysis — Interactive Dashboard.

Streamlit dashboard for the E-Commerce Data Analysis & Marketing Strategy
project. Reads the cleaned data and model outputs already in this repo
(cleaned_data/ and output/) and turns the static analysis (phase1-4 scripts)
into an interactive dashboard.

Run locally:
    pip install -r requirements.txt
    streamlit run app.py

Deploy: Streamlit Community Cloud -> New app -> this repo, branch main,
main file app.py.

Data note: the underlying data is a sample e-commerce dataset
(20,000 orders, Jan 2024 - Nov 2025). It demonstrates end-to-end analysis
from raw data to marketing decisions; it is not a real company's live data.
"""

import os

import pandas as pd
import streamlit as st

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLEAN_DIR = os.path.join(BASE_DIR, "cleaned_data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

st.set_page_config(
    page_title="E-Commerce Data Analysis Dashboard",
    page_icon="📊",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------


@st.cache_data
def load_orders():
    df = pd.read_csv(
        os.path.join(CLEAN_DIR, "orders_cleaned.csv"),
        parse_dates=["order_date"],
    )
    return df


@st.cache_data
def load_items_products():
    items = pd.read_csv(os.path.join(CLEAN_DIR, "order_items_cleaned.csv"))
    products = pd.read_csv(os.path.join(CLEAN_DIR, "products_cleaned.csv"))
    merged = items.merge(products, on="product_id", how="left")
    return items, products, merged


@st.cache_data
def load_events():
    return pd.read_csv(
        os.path.join(CLEAN_DIR, "events_cleaned.csv"),
        parse_dates=["event_timestamp"],
        usecols=["user_id", "product_id", "event_type", "event_timestamp"],
    )


@st.cache_data
def load_customer_master():
    return pd.read_csv(
        os.path.join(CLEAN_DIR, "customer_master.csv"),
        usecols=[
            "user_id",
            "city",
            "gender",
            "frequency",
            "monetary_value",
            "avg_order_value",
            "recency",
        ],
    )


@st.cache_data
def load_model_outputs():
    out = {}
    for name, fname in [
        ("high_value", "high_value_users.csv"),
        ("churn_risk", "churn_risk_users.csv"),
        ("abandoned", "abandoned_cart_users.csv"),
        ("clv_pred", "clv_predictions.csv"),
        ("demand", "demand_forecast.csv"),
    ]:
        path = os.path.join(OUTPUT_DIR, fname)
        try:
            out[name] = pd.read_csv(path)
        except FileNotFoundError:
            out[name] = None
    return out


orders = load_orders()
items, products, merged_items = load_items_products()
events = load_events()
customers = load_customer_master()
model = load_model_outputs()

# ---------------------------------------------------------------------------
# Sidebar: navigation + filters
# ---------------------------------------------------------------------------

st.sidebar.title("📊 E-Commerce Dashboard")
page = st.sidebar.radio(
    "Page",
    ["Overview", "Customers", "Products & Funnel", "Recommendations"],
)

st.sidebar.header("Filters")
min_date = orders["order_date"].min().date()
max_date = orders["order_date"].max().date()
date_range = st.sidebar.date_input(
    "Order date range", value=(min_date, max_date),
    min_value=min_date, max_value=max_date,
)
status_options = sorted(orders["order_status"].unique().tolist())
status_filter = st.sidebar.multiselect(
    "Order status", options=status_options, default=status_options,
)
category_options = sorted(products["category"].dropna().unique().tolist())
category_filter = st.sidebar.multiselect(
    "Product category", options=category_options, default=category_options,
)

# Apply filters (orders-based views)
if isinstance(date_range, (list, tuple)) and len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    f_orders = orders[
        (orders["order_date"] >= start)
        & (orders["order_date"] < end + pd.Timedelta(days=1))
        & (orders["order_status"].isin(status_filter))
    ]
else:
    f_orders = orders[orders["order_status"].isin(status_filter)]

f_items = merged_items[
    merged_items["category"].isin(category_filter)
    & merged_items["order_id"].isin(f_orders["order_id"])
]

st.sidebar.markdown("---")
st.sidebar.caption(
    "Sample e-commerce dataset: 20,000 orders, Jan 2024 – Nov 2025. "
    "Revenue KPIs follow the original analysis and include all order "
    "statuses (incl. cancelled / returned) unless filtered above."
)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------

st.title("📊 E-Commerce Data Analysis & Marketing Strategy")
st.info(
    "Built on a sample e-commerce dataset (20,000 orders) — demonstrates "
    "end-to-end analysis from raw data to marketing decisions. "
    "This is not a real company's live data."
)

# ===========================================================================
# PAGE 1 — OVERVIEW
# ===========================================================================
if page == "Overview":
    total_revenue = f_orders["total_amount"].sum()
    n_orders = len(f_orders)
    aov = f_orders["total_amount"].mean() if n_orders else 0
    n_customers = f_orders["user_id"].nunique()
    hv = model["high_value"]
    churn = model["churn_risk"]
    abandoned = model["abandoned"]
    cart_users = events[events["event_type"] == "cart"]["user_id"].nunique()
    abandon_rate = len(abandoned) / cart_users * 100 if abandoned is not None and cart_users else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total revenue", f"${total_revenue:,.0f}")
    c2.metric("Orders", f"{n_orders:,}")
    c3.metric("Average order value", f"${aov:,.2f}")
    c4.metric("Customers with orders", f"{n_customers:,}")
    c5, c6, c7, c8 = st.columns(4)
    c5.metric("High-value customers (top 20%)", f"{len(hv):,}" if hv is not None else "—")
    c6.metric(
        "Avg CLV, high-value segment",
        f"${hv['historical_clv'].mean():,.0f}" if hv is not None else "—",
    )
    c7.metric("Churn-risk customers", f"{len(churn):,}" if churn is not None else "—")
    c8.metric("Cart abandonment rate", f"{abandon_rate:.2f}%")

    st.subheader("Revenue over time (monthly)")
    monthly = (
        f_orders.set_index("order_date")["total_amount"]
        .resample("ME").sum().reset_index()
    )
    monthly["month"] = monthly["order_date"].dt.strftime("%Y-%m")
    st.line_chart(monthly.set_index("month")["total_amount"])
    st.caption(
        "November 2025 is a partial month (data ends 14 Nov 2025), "
        "which explains the lower bar."
    )

    left, right = st.columns(2)
    with left:
        st.subheader("Revenue by category")
        cat_rev = (
            f_items.groupby("category")["item_total"].sum()
            .sort_values(ascending=False)
        )
        st.bar_chart(cat_rev)
        st.caption(
            "Electronics dominates revenue. The category filter in the "
            "sidebar applies here."
        )
    with right:
        st.subheader("Orders by status")
        status_counts = f_orders["order_status"].value_counts()
        st.bar_chart(status_counts)
        status_rev = (
            f_orders.groupby("order_status")["total_amount"].sum()
            .sort_values(ascending=False)
        )
        st.dataframe(
            pd.DataFrame(
                {"Orders": status_counts, "Revenue": status_rev}
            ).style.format({"Revenue": "${:,.0f}"}),
            width="stretch",
        )

# ===========================================================================
# PAGE 2 — CUSTOMERS
# ===========================================================================
elif page == "Customers":
    st.subheader("Customer lifetime value (CLV)")
    hist_clv = (
        f_orders.groupby("user_id")["total_amount"].sum().rename("historical_clv")
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Customers with orders", f"{len(hist_clv):,}")
    c2.metric("Mean historical CLV", f"${hist_clv.mean():,.2f}")
    c3.metric("Median historical CLV", f"${hist_clv.median():,.2f}")
    st.bar_chart(hist_clv.clip(upper=hist_clv.quantile(0.99)))
    st.caption(
        "Historical CLV = total spend per customer. Chart clipped at the "
        "99th percentile so the long tail does not hide the distribution."
    )

    left, right = st.columns(2)
    with left:
        st.subheader("Top high-value customers")
        hv = model["high_value"]
        if hv is not None:
            st.dataframe(
                hv.sort_values("historical_clv", ascending=False)
                .head(10)
                .style.format({"historical_clv": "${:,.2f}"}),
                width="stretch",
                hide_index=True,
            )
            st.caption(
                f"Top 20% segment: {len(hv):,} customers, "
                f"average CLV ${hv['historical_clv'].mean():,.2f}."
            )
    with right:
        st.subheader("Churn risk")
        churn = model["churn_risk"]
        if churn is not None:
            st.metric("Customers flagged at risk", f"{len(churn):,}")
            st.caption(
                "Churn = no purchase in the last 90 days (Random Forest "
                "model from phase 3). Note: every flagged customer scores a "
                "churn probability of 1.0 in the saved output, so the list "
                "is effectively the recency > 90 days segment — use it for "
                "win-back targeting, not as a ranked probability."
            )
            st.dataframe(
                churn.head(10), width="stretch", hide_index=True
            )

    st.subheader("Where customers are & how often they buy")
    c1, c2 = st.columns(2)
    with c1:
        st.write("**Top 10 cities by customer count**")
        st.bar_chart(customers["city"].value_counts().head(10))
    with c2:
        st.write("**Purchase frequency distribution**")
        st.bar_chart(customers["frequency"].value_counts().sort_index())
        st.caption("Most customers in this sample bought only once or twice.")

    st.subheader("Targeting recommendations")
    st.markdown(
        """
- **High-value segment (1,727 customers, avg CLV $3,661):** lookalike
  targeting and early access to new drops — they drive a
  disproportionate share of revenue.
- **Churn-risk segment (6,345 customers):** win-back email sequence with
  a time-limited offer; prioritise those with the highest historical
  spend first.
- **One-time buyers:** the largest group by frequency — a second-purchase
  incentive within 30 days of the first order is the cheapest growth lever.
"""
    )

# ===========================================================================
# PAGE 3 — PRODUCTS & FUNNEL
# ===========================================================================
elif page == "Products & Funnel":
    st.subheader("Top products by revenue")
    top_products = (
        f_items.groupby("product_name")["item_total"].sum()
        .sort_values(ascending=False).head(10)
    )
    st.bar_chart(top_products)

    st.subheader("Category performance")
    cat_table = (
        f_items.groupby("category")
        .agg(
            revenue=("item_total", "sum"),
            units_sold=("quantity", "sum"),
            avg_rating=("rating", "mean"),
            products=("product_id", "nunique"),
        )
        .sort_values("revenue", ascending=False)
    )
    st.dataframe(
        cat_table.style.format(
            {"revenue": "${:,.0f}", "avg_rating": "{:.2f}"}
        ),
        width="stretch",
    )
    st.caption(
        "Electronics is ~42% of revenue. Groceries and Books are the "
        "smallest revenue categories despite having similar product counts."
    )

    st.subheader("Conversion funnel (unique users)")
    view_users = events[events["event_type"] == "view"]["user_id"].nunique()
    wish_users = events[events["event_type"] == "wishlist"]["user_id"].nunique()
    cart_users = events[events["event_type"] == "cart"]["user_id"].nunique()
    purchase_event_users = events[events["event_type"] == "purchase"]["user_id"].nunique()
    order_users = f_orders["user_id"].nunique()
    funnel = pd.DataFrame(
        {
            "Stage": [
                "Viewed a product",
                "Added to wishlist",
                "Added to cart",
                "Purchase event",
                "Placed an order",
            ],
            "Users": [
                view_users,
                wish_users,
                cart_users,
                purchase_event_users,
                order_users,
            ],
        }
    )
    funnel["% of viewers"] = (funnel["Users"] / view_users * 100).round(1)
    st.bar_chart(funnel.set_index("Stage")["Users"])
    st.dataframe(funnel, width="stretch", hide_index=True)
    st.warning(
        "Data quirk — more users placed an order (8,635) than added to cart "
        "(6,994). Many orders in this sample have no recorded cart event, "
        "so view → cart → purchase is not a clean funnel here. Treat the "
        "cart abandonment rate (13.84% of cart users never purchased) as "
        "the reliable drop-off metric, not the raw stage counts."
    )

    st.subheader("Most-added-to-cart products")
    cart_products = (
        events[events["event_type"] == "cart"]
        .merge(products, on="product_id", how="left")
        .groupby(["product_name", "category"]).size()
        .reset_index(name="times_added_to_cart")
        .sort_values("times_added_to_cart", ascending=False)
        .head(10)
    )
    st.dataframe(cart_products, width="stretch", hide_index=True)

    st.subheader("Reviews & ratings")
    reviews = pd.read_csv(
        os.path.join(CLEAN_DIR, "reviews_cleaned.csv"), usecols=["rating"]
    )
    c1, c2 = st.columns(2)
    c1.metric("Reviews", f"{len(reviews):,}")
    c2.metric("Average rating", f"{reviews['rating'].mean():.2f} / 5")
    st.bar_chart(reviews["rating"].value_counts().sort_index())
    st.caption(
        "Rating distribution is centred on 4 stars. The original analysis "
        "also reported review sentiment of 49.6% positive / 40.1% neutral / "
        "10.3% negative."
    )

# ===========================================================================
# PAGE 4 — RECOMMENDATIONS
# ===========================================================================
elif page == "Recommendations":
    st.subheader("What to do next — with the numbers behind it")

    st.markdown(
        """
### 1. Win back churn-risk customers
**6,345 customers** (63% of the 10,000-customer base) have not purchased
in 90+ days. Start with the highest historical spenders in that group —
a win-back email flow with a time-limited offer. Even a 5% recovery is
~300 returning customers.

### 2. Recover abandoned carts
**968 users** added to cart and never purchased — a **13.84%**
abandonment rate. Trigger a cart-recovery email/SMS within 24 hours,
showing the exact products left in the cart (see the most-added-to-cart
products on the Products page).

### 3. Fix the Electronics concentration risk
Electronics is **~$4.96M of $11.9M revenue (~42%)**. Growth in the next
tier — Automotive ($2.50M) and Home & Kitchen ($1.13M) — reduces
dependence on one category. Cross-sell Electronics buyers into
Home & Kitchen accessories.

### 4. Grow the long tail of categories
Groceries ($89k) and Books ($275k) earn the least despite similar
product counts. Test bundling and category-specific promotions rather
than site-wide discounts.

### 5. Turn one-time buyers into repeat buyers
Most customers bought only once or twice. A second-purchase incentive
within 30 days of the first order targets the largest reachable group.
"""
    )

    st.subheader("Demand forecast (daily units sold)")
    demand = model["demand"]
    if demand is not None:
        demand = demand.copy()
        demand["date"] = pd.to_datetime(demand["date"])
        daily = demand.set_index("date")["quantity"].resample("D").sum()
        ma7 = daily.rolling(7).mean()
        ma30 = daily.rolling(30).mean()
        chart_df = pd.DataFrame(
            {"Daily units": daily, "7-day MA": ma7, "30-day MA": ma30}
        )
        st.line_chart(chart_df)
        st.caption(
            "Daily units sold with 7-day and 30-day moving averages "
            "(from output/demand_forecast.csv, aggregated to daily)."
        )

    st.subheader("Predicted CLV — next 30 days (BG/NBD model)")
    clv_pred = model["clv_pred"]
    if clv_pred is not None:
        c1, c2 = st.columns(2)
        c1.metric(
            "Mean predicted purchases (30d)",
            f"{clv_pred['predicted_purchases_30d'].mean():.3f}",
        )
        c2.metric(
            "Mean predicted CLV (30d)",
            f"${clv_pred['predicted_clv_30d'].mean():,.2f}",
        )
        st.caption(
            "Predictions from the BG/NBD model in phase 3. Use them to "
            "rank customers for the next campaign, not as a revenue "
            "guarantee."
        )

    st.subheader("About this dashboard")
    st.markdown(
        """
- **Source:** `cleaned_data/` and `output/` in this repo — the same files
  the phase 1–4 analysis scripts produced.
- **Stack:** Python, pandas, Streamlit. See `requirements.txt`.
- **Reproduce the analysis:** run the `phase*.py` scripts, then
  `streamlit run app.py`.
- **Data:** sample e-commerce dataset, 20,000 orders, Jan 2024 – Nov 2025.
  Not a real company's live data.
"""
    )
