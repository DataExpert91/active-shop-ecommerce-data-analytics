import pandas as pd
import math
def calculate_kpis(data):

    # Get datasets
    orders = data["orders"]
    order_items = data["order_items"]
    products = data["products"]

    # Use only delivered orders
    delivered_orders = orders[
        orders["status"] == "delivered"
    ]

    # 1. Total Revenue
    total_revenue = delivered_orders["order_amount"].sum()

    # 2. Number of Orders
    total_orders = delivered_orders["order_id"].nunique()

    # 3. Average Order Value
    average_order_value = total_revenue / total_orders

    # 4. Number of Customers
    total_customers = delivered_orders["customer_id"].nunique()

    # 5. Gross Profit
    profit_data = delivered_orders[
        ["order_id", "order_amount", "gross_amount"]
    ].merge(order_items, on="order_id", how="inner")

    profit_data = profit_data.merge(
        products[["product_id", "unit_cost"]],
        on="product_id",
        how="left"
    )

    # Allocate order discounts proportionally across items
    profit_data["net_revenue"] = (
        profit_data["line_amount"]
        * profit_data["order_amount"]
        / profit_data["gross_amount"]
    )

    profit_data["gross_profit"] = (
        profit_data["net_revenue"]
        - profit_data["quantity"] * profit_data["unit_cost"]
    )

    total_gross_profit = profit_data["gross_profit"].sum()

    return {
        "revenue": total_revenue,
        "orders": total_orders,
        "average_order_value": average_order_value,
        "customers": total_customers,
        "gross_profit": total_gross_profit
    }
def calculate_top_products(data):

    # Get datasets
    orders = data["orders"]
    order_items = data["order_items"]
    products = data["products"]

    # Use only delivered orders
    delivered_orders = orders[
        orders["status"] == "delivered"
    ]

    # Prepare product data
    product_data = delivered_orders[
        ["order_id", "order_amount", "gross_amount"]
    ].merge(
        order_items,
        on="order_id"
    )

    product_data = product_data.merge(
        products[["product_id", "product_name"]],
        on="product_id"
    )

    # Allocate discounts proportionally across items
    product_data["net_revenue"] = (
        product_data["line_amount"]
        * product_data["order_amount"]
        / product_data["gross_amount"]
    )

    # Calculate revenue by product
    top_products = (
        product_data
        .groupby("product_name")["net_revenue"]
        .sum()
        .nlargest(10)
        .reset_index()
    )

    top_products.columns = ["Product", "Revenue"]

    return top_products

def calculate_ab_test(data):

    import math

    # Get sessions
    sessions = data["sessions"].copy()

    # Convert session_start to datetime
    sessions["session_start"] = pd.to_datetime(
        sessions["session_start"]
    )

    # Sort sessions by customer and session date
    sessions = sessions.sort_values(
        ["customer_id", "session_start"]
    )

    # Keep only the first session per customer
    first_sessions = sessions.drop_duplicates(
        subset="customer_id",
        keep="first"
    )

    # Calculate results for each group
    results = (
        first_sessions
        .groupby("ab_group")["converted"]
        .agg(["count", "sum"])
    )

    # Group A
    n_a = results.loc["A", "count"]
    conversions_a = results.loc["A", "sum"]
    rate_a = conversions_a / n_a

    # Group B
    n_b = results.loc["B", "count"]
    conversions_b = results.loc["B", "sum"]
    rate_b = conversions_b / n_b

    # Difference in conversion rates (B - A)
    difference = rate_b - rate_a

    # Pooled conversion rate
    pooled_rate = (
        conversions_a + conversions_b
    ) / (n_a + n_b)

    # Standard error for Z-test
    standard_error = math.sqrt(
        pooled_rate * (1 - pooled_rate) *
        (1 / n_a + 1 / n_b)
    )

    # Z-statistic
    z_statistic = difference / standard_error

    # Two-sided p-value
    p_value = math.erfc(
        abs(z_statistic) / math.sqrt(2)
    )

    # 95% confidence interval
    ci_standard_error = math.sqrt(
        rate_a * (1 - rate_a) / n_a +
        rate_b * (1 - rate_b) / n_b
    )

    ci_lower = difference - 1.96 * ci_standard_error
    ci_upper = difference + 1.96 * ci_standard_error

    return {
        "group_a_size": n_a,
        "group_b_size": n_b,
        "conversions_a": conversions_a,
        "conversions_b": conversions_b,
        "conversion_a": rate_a * 100,
        "conversion_b": rate_b * 100,
        "difference": difference * 100,
        "p_value": p_value,
        "ci_lower": ci_lower * 100,
        "ci_upper": ci_upper * 100
    }

def calculate_category_analysis(data):

    # Get datasets
    orders = data["orders"]
    order_items = data["order_items"]
    products = data["products"]

    # Use only delivered orders
    delivered_orders = orders[
        orders["status"] == "delivered"
    ]

    # Prepare category data
    category_data = delivered_orders[
        ["order_id", "order_amount", "gross_amount"]
    ].merge(
        order_items,
        on="order_id",
        how="inner"
    )

    category_data = category_data.merge(
        products[["product_id", "category", "unit_cost"]],
        on="product_id",
        how="left"
    )

    # Allocate discounts proportionally across items
    category_data["net_revenue"] = (
        category_data["line_amount"]
        * category_data["order_amount"]
        / category_data["gross_amount"]
    )

    # Calculate gross profit
    category_data["gross_profit"] = (
        category_data["net_revenue"]
        - category_data["quantity"] * category_data["unit_cost"]
    )

    # Group results by category
    category_analysis = (
        category_data
        .groupby("category")[["net_revenue", "gross_profit"]]
        .sum()
        .reset_index()
    )

    return category_analysis