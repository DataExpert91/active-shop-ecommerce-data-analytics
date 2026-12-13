import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.data_loader import load_data

# Page title
st.title("Customers & Marketing")
st.markdown("Customer behavior, marketing performance, and promotional analysis.")

# Load datasets
data = load_data()

# Get delivered orders
delivered_orders = data["orders"][
    data["orders"]["status"] == "delivered"
]

# Revenue by customer
customer_revenue = (
    delivered_orders
    .groupby("customer_id")["order_amount"]
    .sum()
    .reset_index()
    .sort_values("order_amount", ascending=False)
    .head(10)
)

st.subheader("Top 10 Customers by Revenue")

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(
    customer_revenue["customer_id"].astype(str),
    customer_revenue["order_amount"]
)

ax.set_xlabel("Revenue (€)")
ax.set_ylabel("Customer")
ax.set_title("Top 10 Customers by Revenue")

ax.invert_yaxis()

# Add revenue labels
ax.bar_label(
    bars,
    labels=[f"€{value:,.2f}" for value in customer_revenue["order_amount"]],
    padding=5
)

# Add space for labels
ax.set_xlim(0, customer_revenue["order_amount"].max() * 1.20)

plt.tight_layout()
st.pyplot(fig)

# Conversion rate by marketing channel
sessions = data["sessions"].copy()

sessions["channel"] = (
    sessions["channel"]
    .fillna("Unknown")
    .replace("", "Unknown")
)

channel_analysis = (
    sessions
    .groupby("channel")
    .agg(
        Sessions=("session_id", "count"),
        Conversions=("converted", "sum")
    )
    .reset_index()
)

channel_analysis["Conversion Rate"] = (
    channel_analysis["Conversions"]
    / channel_analysis["Sessions"] * 100
)

channel_analysis = channel_analysis.sort_values(
    "Conversion Rate",
    ascending=True
)

st.subheader("Conversion Rate by Marketing Channel")

fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.barh(
    channel_analysis["channel"],
    channel_analysis["Conversion Rate"]
)

ax.set_xlabel("Conversion Rate (%)")
ax.set_ylabel("Marketing Channel")
ax.set_title("Conversion Rate by Marketing Channel")

ax.set_xlim(0, channel_analysis["Conversion Rate"].max() * 1.15)

for bar in bars:
    width = bar.get_width()
    ax.text(
        width + 0.3,
        bar.get_y() + bar.get_height() / 2,
        f"{width:.2f}%",
        va="center"
    )

plt.tight_layout()
st.pyplot(fig)

# Customer distribution by loyalty level
loyalty_counts = (
    data["customers"]
    .groupby("loyalty_level")["customer_id"]
    .nunique()
    .sort_values(ascending=True)
)

st.subheader("Customers by Loyalty Level")

fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.barh(
    loyalty_counts.index,
    loyalty_counts.values
)

ax.set_xlabel("Number of Customers")
ax.set_ylabel("Loyalty Level")
ax.set_title("Customer Distribution by Loyalty Level")

ax.bar_label(bars, padding=5, fmt="%.0f")

ax.set_xlim(0, loyalty_counts.max() * 1.15)

plt.tight_layout()
st.pyplot(fig)

# Promo code analysis
delivered_orders = data["orders"][
    data["orders"]["status"] == "delivered"
].copy()

promo_analysis = (
    delivered_orders
    .groupby("promo_code")
    .agg(
        Orders=("order_id", "nunique"),
        Revenue=("order_amount", "sum")
    )
    .reset_index()
)

# Promo code usage
promo_usage = promo_analysis.sort_values(
    "Orders",
    ascending=True
)

st.subheader("Promo Code Usage")

fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.barh(
    promo_usage["promo_code"],
    promo_usage["Orders"]
)

ax.set_xlabel("Number of Orders")
ax.set_ylabel("Promo Code")
ax.set_title("Orders by Promo Code")

ax.bar_label(bars, padding=5, fmt="%.0f")
ax.set_xlim(0, promo_usage["Orders"].max() * 1.15)

plt.tight_layout()
st.pyplot(fig)

# Revenue by promo code
promo_revenue = promo_analysis.sort_values(
    "Revenue",
    ascending=True
)

st.subheader("Revenue by Promo Code")

fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.barh(
    promo_revenue["promo_code"],
    promo_revenue["Revenue"]
)

ax.set_xlabel("Revenue (€)")
ax.set_ylabel("Promo Code")
ax.set_title("Revenue by Promo Code")

ax.bar_label(
    bars,
    labels=[f"€{value:,.2f}" for value in promo_revenue["Revenue"]],
    padding=5
)

ax.set_xlim(0, promo_revenue["Revenue"].max() * 1.20)

plt.tight_layout()
st.pyplot(fig)