import pandas as pd
import streamlit as st
from pathlib import Path


# Path to processed data
DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"


@st.cache_data
def load_data():

    customers = pd.read_csv(DATA_DIR / "customers.csv")
    products = pd.read_csv(DATA_DIR / "products.csv")
    sessions = pd.read_csv(DATA_DIR / "sessions.csv")
    orders = pd.read_csv(DATA_DIR / "orders.csv")
    order_items = pd.read_csv(DATA_DIR / "order_items.csv")

    return {
        "customers": customers,
        "products": products,
        "sessions": sessions,
        "orders": orders,
        "order_items": order_items
    }