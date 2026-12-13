
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.data_loader import load_data
from utils.calculations import calculate_top_products, calculate_category_analysis


# Page title
st.title("Sales")
st.markdown("Sales performance by month, category, product, and region.")

# Load datasets
data = load_data()

# Date filter
orders = data["orders"].copy()
orders["order_date"] = pd.to_datetime(orders["order_date"])

min_date = orders["order_date"].min().date()
max_date = orders["order_date"].max().date()

# Initialize shared date range
if "selected_dates" not in st.session_state:
    st.session_state["selected_dates"] = (min_date, max_date)

# Initialize Sales date filter
if "sales_dates" not in st.session_state:
    st.session_state["sales_dates"] = st.session_state["selected_dates"]


# Update shared date range
def update_sales_dates():
    st.session_state["selected_dates"] = st.session_state["sales_dates"]


selected_dates = st.date_input(
    "Select date range",
    value=st.session_state["sales_dates"],
    min_value=min_date,
    max_value=max_date,
    key="sales_dates",
    on_change=update_sales_dates
)


# Filter delivered orders
if len(selected_dates) == 2:

    start_date, end_date = selected_dates

    filtered_orders = orders[
        (orders["order_date"].dt.date >= start_date) &
        (orders["order_date"].dt.date <= end_date) &
        (orders["status"] == "delivered")
    ]

    filtered_data = data.copy()
    filtered_data["orders"] = filtered_orders

    # Monthly revenue
    monthly_revenue = (
        filtered_orders
        .groupby(filtered_orders["order_date"].dt.to_period("M"))["order_amount"]
        .sum()
        .reset_index()
    )

    monthly_revenue["order_date"] = monthly_revenue["order_date"].astype(str)

    monthly_revenue = monthly_revenue.rename(columns={
        "order_date": "Order Date",
        "order_amount": "Amount"
    })

    st.subheader("Revenue Over Time")

    st.line_chart(
        monthly_revenue,
        x="Order Date",
        y="Amount"
    )

        # Revenue by category
    category_revenue = calculate_category_analysis(filtered_data)

    category_revenue = category_revenue.sort_values(
        "net_revenue",
        ascending=False
    )

    category_revenue = category_revenue.rename(columns={
        "category": "Category",
        "net_revenue": "Revenue"
    })

    st.subheader("Revenue by Category")

    st.bar_chart(
        category_revenue,
        x="Category",
        y="Revenue"
    )

    # Top 10 products by revenue
    top_products = calculate_top_products(filtered_data)

    st.subheader("Top 10 Products by Revenue")

    fig, ax = plt.subplots(figsize=(10, 6))

    bars = ax.barh(
        top_products["Product"],
        top_products["Revenue"]
    )

    ax.set_xlim(0, top_products["Revenue"].max() * 1.15)
    ax.set_xlabel("Revenue (€)")
    ax.set_ylabel("Product")
    ax.set_title("")

    # Display revenue values at the end of each bar
    ax.bar_label(
        bars,
        labels=[f"€{value:,.2f}" for value in top_products["Revenue"]],
        padding=5
    )

    plt.tight_layout()
    st.pyplot(fig)

    
    # Revenue by region
    region_data = filtered_orders.merge(
        data["customers"][["customer_id", "region"]],
        on="customer_id",
        how="left"
    )

    region_revenue = (
        region_data
        .groupby("region")["order_amount"]
        .sum()
        .reset_index()
        .sort_values("order_amount", ascending=True)
    )

    st.subheader("Revenue by Region")

    fig, ax = plt.subplots(figsize=(10, 5))

    bars = ax.barh(
        region_revenue["region"],
        region_revenue["order_amount"]
    )

    ax.set_xlabel("Revenue (€)")
    ax.set_ylabel("Region")
    ax.set_title("Revenue by Region")
    ax.set_xlim(0, region_revenue["order_amount"].max() * 1.20)

    # Display revenue values at the end of each bar
    ax.bar_label(
        bars,
        labels=[f"€{value:,.2f}" for value in region_revenue["order_amount"]],
        padding=5
    )

    plt.tight_layout()
    st.pyplot(fig)


else:
    st.info("Please select a date range.")
