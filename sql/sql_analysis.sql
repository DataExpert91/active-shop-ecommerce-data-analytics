-- =====================================================
-- ActiveShop SQL Analysis
-- PostgreSQL
-- =====================================================


-- =====================================================
-- 1. BUSINESS METRICS
-- =====================================================
-- Key business performance indicators:
-- 1. Successful orders
-- 2. Total revenue
-- 3. Average order value (AOV)
-- 4. Median order value
-- 5. Unique customers
-- =====================================================

-- 1.1. Successful Orders

SELECT
    COUNT(*) AS successful_orders
FROM orders
WHERE status = 'delivered';

-- 1.2. Total Revenue

SELECT
    SUM(order_amount) AS total_revenue
FROM orders
WHERE status = 'delivered';

-- 1.3. Average Order Value

SELECT
    Round(AVG(order_amount),2) AS average_order_value
FROM orders
WHERE status = 'delivered';

-- 1.4. Median Order Value

SELECT
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY order_amount) AS median_order_value
FROM orders
WHERE status = 'delivered';

-- 1.5. Unique Customers

SELECT
    COUNT(DISTINCT customer_id) AS unique_customers
FROM orders
;

-- 1.5.1 Total Customers

SELECT
    COUNT(DISTINCT customer_id) AS total_customers
FROM customers;

-- =====================================================
-- 2. MONTHLY SALES ANALYSIS
-- =====================================================
-- Analyze monthly sales performance and revenue trends.
--
-- Key metrics:
-- 1. Monthly revenue
-- 2. Number of successful orders
-- 3. Average order value (AOV)
-- 4. Revenue change compared to the previous month
--
-- Use LAG() to compare monthly revenue with the
-- previous month.
-- =====================================================

-- 2.1. Monthly Revenue

SELECT
    DATE_TRUNC('month', order_date) AS sales_month,
    SUM(order_amount) AS monthly_revenue
FROM orders
WHERE status = 'delivered'
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY sales_month;

-- 2.2. Monthly Successful Orders

SELECT
    DATE_TRUNC('month', order_date) AS sales_month,
    COUNT(*) AS successful_orders
FROM orders
WHERE status = 'delivered'
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY sales_month;

-- 2.3. Monthly Average Order Value

SELECT
    DATE_TRUNC('month', order_date) AS sales_month,
    Round(AVG(order_amount),2) AS average_order_value
FROM orders
WHERE status = 'delivered'
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY sales_month;

-- 2.4. Monthly Revenue Change

SELECT
    sales_month,
    monthly_revenue,
    LAG(monthly_revenue) OVER (ORDER BY sales_month) AS previous_month_revenue,
    monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY sales_month) AS revenue_change
FROM (
    SELECT
        DATE_TRUNC('month', order_date) AS sales_month,
        SUM(order_amount) AS monthly_revenue
    FROM orders
    WHERE status = 'delivered'
    GROUP BY DATE_TRUNC('month', order_date)
) AS monthly_sales
ORDER BY sales_month;

-- =====================================================
-- 3. CATEGORIES AND PRODUCTS
-- =====================================================
-- Analyze product and category performance.
--
-- Key metrics:
-- 1. Top categories by revenue
-- 2. Top categories by gross profit
-- 3. Top 5 products by revenue
-- 4. Top 5 products by quantity sold
--
-- Gross Profit = Net Revenue - Product Cost
-- Net Revenue must account for order-level discounts.
-- =====================================================

-- 3.1. Top Categories by Revenue

SELECT
    p.category,
    SUM(oi.line_amount * (1 - o.discount_percent / 100)) AS net_revenue
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
WHERE o.status = 'delivered'
GROUP BY p.category
ORDER BY net_revenue DESC;

-- 3.2. Top Categories by Gross Profit

SELECT
    p.category,
    SUM(
        oi.line_amount * (1 - o.discount_percent / 100)
        - p.unit_cost * oi.quantity
    ) AS gross_profit
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
WHERE o.status = 'delivered'
GROUP BY p.category
ORDER BY gross_profit DESC;

-- 3.3. Top 5 Products by Revenue

SELECT
    p.product_id,
    p.product_name,
    SUM(
        oi.line_amount * (1 - o.discount_percent / 100)
    ) AS net_revenue
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
WHERE o.status = 'delivered'
GROUP BY p.product_id, p.product_name
ORDER BY net_revenue DESC
LIMIT 5;

-- 3.4. Top 5 Products by Quantity Sold

SELECT
    p.product_id,
    p.product_name,
    SUM(oi.quantity) AS total_quantity_sold
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
WHERE o.status = 'delivered'
GROUP BY p.product_id, p.product_name
ORDER BY total_quantity_sold DESC
LIMIT 5;

-- =====================================================
-- 4. PRODUCT RANKING WITHIN CATEGORIES
-- =====================================================
-- Identify the top 3 products by revenue within each category.
--
-- Use a window function to rank products within categories.
-- =====================================================

-- 4.1. Top 3 Products Within Each Category

SELECT
    category,
    product_id,
    product_name,
    net_revenue,
    product_rank
FROM (
    SELECT
        p.category,
        p.product_id,
        p.product_name,
        SUM(
            oi.line_amount * (1 - o.discount_percent / 100)
        ) AS net_revenue,
        RANK() OVER (
            PARTITION BY p.category
            ORDER BY SUM(
                oi.line_amount * (1 - o.discount_percent / 100)
            ) DESC
        ) AS product_rank
    FROM order_items oi
    JOIN orders o
        ON oi.order_id = o.order_id
    JOIN products p
        ON oi.product_id = p.product_id
    WHERE o.status = 'delivered'
    GROUP BY
        p.category,
        p.product_id,
        p.product_name
) AS ranked_products
WHERE product_rank <= 3
ORDER BY category, product_rank;

-- =====================================================
-- 5. CUSTOMER ANALYSIS
-- =====================================================
-- Analyze customer purchasing behavior.
--
-- Key metrics:
-- 1. Top 10 customers by revenue
-- 2. Customers with the highest number of successful orders
-- 3. Share of customers with more than one successful order
-- =====================================================

-- 5.1. Top 10 Customers by Revenue

SELECT
    o.customer_id,
    SUM(o.order_amount) AS total_revenue
FROM orders o
WHERE o.status = 'delivered'
GROUP BY o.customer_id
ORDER BY total_revenue DESC
LIMIT 10;

-- 5.2. Customers by Number of Successful Orders

SELECT
    customer_id,
    COUNT(*) AS successful_orders
FROM orders
WHERE status = 'delivered'
GROUP BY customer_id
ORDER BY successful_orders DESC
LIMIT 10;

-- 5.3. Share of Customers with More Than One Successful Order

SELECT
    COUNT(*) FILTER (WHERE successful_orders > 1) * 100.0
    / COUNT(*) AS customer_share_percent
FROM (
    SELECT
        customer_id,
        COUNT(*) AS successful_orders
    FROM orders
    WHERE status = 'delivered'
    GROUP BY customer_id
) AS customer_orders;

-- =====================================================
-- 6. MARKETING CHANNEL ANALYSIS
-- =====================================================
-- Analyze marketing channel performance using session data.
--
-- Key metrics:
-- 1. Number of sessions by channel
-- 2. Conversion rate to orders
-- 3. Number of orders by channel
-- 4. Revenue by channel
-- =====================================================

-- 6.1. Sessions by Channel

SELECT
    COALESCE(NULLIF(channel, ''), 'Unknown') AS channel,
    COUNT(*) AS total_sessions
FROM sessions
GROUP BY COALESCE(NULLIF(channel, ''), 'Unknown')
ORDER BY total_sessions DESC;

-- 6.2. Conversion Rate by Channel

SELECT
    COALESCE(NULLIF(channel, ''), 'Unknown') AS channel,
    COUNT(*) AS total_sessions,
    SUM(converted) AS converted_sessions,
    ROUND(SUM(converted) * 100.0 / COUNT(*),2) AS conversion_rate
FROM sessions
GROUP BY COALESCE(NULLIF(channel, ''), 'Unknown')
ORDER BY conversion_rate DESC;

-- 6.3. Orders by Channel

SELECT
    COALESCE(NULLIF(channel, ''), 'Unknown') AS channel,
    COUNT(order_id) AS total_orders
FROM sessions
WHERE converted = 1
GROUP BY COALESCE(NULLIF(channel, ''), 'Unknown')
ORDER BY total_orders DESC;

-- 6.4. Revenue by Channel

SELECT
    COALESCE(NULLIF(s.channel, ''), 'Unknown') AS channel,
    SUM(o.order_amount) AS total_revenue
FROM sessions s
JOIN orders o
    ON s.order_id = o.order_id
WHERE o.status = 'delivered'
GROUP BY COALESCE(NULLIF(s.channel, ''), 'Unknown')
ORDER BY total_revenue DESC;

-- =====================================================
-- 7. DISCOUNT ANALYSIS
-- =====================================================
-- Compare orders with and without promo codes.
--
-- Key metrics:
-- 1. Average order value without promo code
-- 2. Average order value with promo code
-- 3. Number of successful orders
-- 4. Total revenue
--
-- Note:
-- This analysis shows associations, not causation.
-- A difference between groups does not prove that
-- discounts caused an increase in sales.
-- =====================================================

-- 7.1. Average Order Value Without Promo Code

SELECT
    ROUND(AVG(order_amount),2) AS average_order_value
FROM orders
WHERE status = 'delivered'
    AND promo_code = 'NONE';

-- 7.2. Average Order Value With Promo Code

SELECT
    ROUND(AVG(order_amount),2) AS average_order_value
FROM orders
WHERE status = 'delivered'
    AND promo_code != 'NONE';

-- 7.3. Number of Orders

SELECT
    promo_code,
    COUNT(*) AS total_orders
FROM orders
WHERE status = 'delivered'
GROUP BY promo_code;

-- 7.4. Revenue

SELECT
    promo_code,
    SUM(order_amount) AS total_revenue
FROM orders
WHERE status = 'delivered'
GROUP BY promo_code;

-- =====================================================
-- 8. ANALYTICAL VIEW CREATION
-- =====================================================
-- Create an analytical view for further analysis
-- in Python and Apache Superset.
--
-- The view contains:
-- 1. Order information
-- 2. Customer information
-- 3. Customer region
-- 4. Marketing channel
-- 5. Order revenue and discount
--
-- One row represents one successful order.
-- =====================================================

-- 8.1. Create Order Analytics View

CREATE OR REPLACE VIEW v_order_analytics AS

SELECT
    o.order_id,
    o.customer_id,
    c.region,
    s.channel,
    o.order_date,
    o.order_amount,
    o.discount_percent,
    o.payment_method,
    o.shipping_type,
    o.delivery_days,
    o.customer_rating,
    oi.total_quantity

FROM orders o

JOIN customers c
    ON o.customer_id = c.customer_id

LEFT JOIN sessions s
    ON o.order_id = s.order_id

LEFT JOIN (
    SELECT
        order_id,
        SUM(quantity) AS total_quantity
    FROM order_items
    GROUP BY order_id
) oi
    ON o.order_id = oi.order_id

WHERE o.status = 'delivered';

-- 8.2. Check Order Analytics View

SELECT *
FROM v_order_analytics
LIMIT 10;

-- Check Total Rows in the View

SELECT
    COUNT(*) AS total_rows
FROM v_order_analytics;






