
import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.calculations import calculate_kpis


# Page title
st.title("Overview")
st.markdown("Key business metrics and overall sales performance.")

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

# Initialize Overview date filter
if "overview_dates" not in st.session_state:
    st.session_state["overview_dates"] = st.session_state["selected_dates"]


# Update shared date range
def update_overview_dates():
    st.session_state["selected_dates"] = st.session_state["overview_dates"]


selected_dates = st.date_input(
    "Select date range",
    value=st.session_state["overview_dates"],
    min_value=min_date,
    max_value=max_date,
    key="overview_dates",
    on_change=update_overview_dates
)


# Filter orders by selected period
if len(selected_dates) == 2:

    start_date, end_date = selected_dates

    filtered_orders = orders[
        (orders["order_date"].dt.date >= start_date) &
        (orders["order_date"].dt.date <= end_date)
    ]

    # Prepare filtered data
    filtered_data = data.copy()
    filtered_data["orders"] = filtered_orders

    # Calculate KPIs
    kpis = calculate_kpis(filtered_data)

    # Display KPIs
    st.subheader("Key Performance Indicators")

    # First row
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.metric("Revenue", f"€{kpis['revenue']:,.0f}")

    with col2:
        with st.container(border=True):
            st.metric("Orders", f"{kpis['orders']:,.0f}")

    with col3:
        with st.container(border=True):
            st.metric(
                "Average Order Value",
                f"€{kpis['average_order_value']:,.2f}"
            )

    # Second row
    col4, col5 = st.columns(2)

    with col4:
        with st.container(border=True):
            st.metric(
                "Customers with at least one purchase",
                f"{kpis['customers']:,.0f}"
            )

    with col5:
        with st.container(border=True):
            st.metric("Gross Profit", f"€{kpis['gross_profit']:,.0f}")

else:
    st.info("Please select a date range.")
