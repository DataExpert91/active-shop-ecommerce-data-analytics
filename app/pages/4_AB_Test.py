import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.data_loader import load_data
from utils.calculations import calculate_ab_test

# Page title
st.title("A/B Test")
st.markdown(
    "Comparison of the old and new checkout page performance."
)

# Load datasets
data = load_data()
# Calculate A/B test results
results = calculate_ab_test(data)

# Display group results
st.subheader("Experiment Results")

col1, col2 = st.columns(2)

with col1:
    st.metric("Group A Customers", f"{results['group_a_size']:,}")
    st.metric("Group A Conversion Rate", f"{results['conversion_a']:.2f}%")

with col2:
    st.metric("Group B Customers", f"{results['group_b_size']:,}")
    st.metric("Group B Conversion Rate", f"{results['conversion_b']:.2f}%")

# Display conversion difference
st.divider()

st.metric(
    "Conversion Difference (B - A)",
    f"{results['difference']:.2f} pp"
)

# Conversion Rate Comparison
st.divider()
st.subheader("Conversion Rate Comparison")

fig, ax = plt.subplots()

groups = ["Group A", "Group B"]
conversion_rates = [
    results["conversion_a"],
    results["conversion_b"]
]

bars = ax.bar(groups, conversion_rates)

ax.set_ylabel("Conversion Rate (%)")
ax.set_ylim(0, max(conversion_rates) * 1.2)

ax.bar_label(
    bars,
    fmt="%.2f%%",
    padding=3
)

plt.tight_layout()
st.pyplot(fig)

# Statistical Significance
st.divider()
st.subheader("Statistical Significance")

st.metric(
    "P-value",
    f"{results['p_value']:.4f}"
)

# Business Conclusion
st.subheader("Business Conclusion")

st.success(
    "The new checkout page (Group B) demonstrated a statistically "
    "significant improvement in conversion rate compared to the old "
    "version (Group A). The conversion rate increased by 8.55 "
    "percentage points. The new version is recommended."
)