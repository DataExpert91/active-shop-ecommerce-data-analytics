
-- =====================================================
-- ActiveShop Database Schema
-- PostgreSQL
-- =====================================================

-- 1. CUSTOMERS
CREATE TABLE customers (
    customer_id VARCHAR(20) NOT NULL,
    signup_date DATE,
    age SMALLINT,
    gender VARCHAR(20),
    city VARCHAR(100),
    region VARCHAR(50),
    acquisition_channel VARCHAR(50),
    loyalty_level VARCHAR(20),
    ab_group VARCHAR(1),

    CONSTRAINT customers_pkey
        PRIMARY KEY (customer_id)
);


-- 2. PRODUCTS
CREATE TABLE products (
    product_id VARCHAR(20) NOT NULL,
    product_name VARCHAR(255),
    category VARCHAR(100),
    brand VARCHAR(100),
    unit_cost NUMERIC(10, 2),
    list_price NUMERIC(10, 2),

    CONSTRAINT products_pkey
        PRIMARY KEY (product_id)
);


-- 3. ORDERS
CREATE TABLE orders (
    order_id VARCHAR(20) NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    order_date DATE,
    status VARCHAR(30),
    payment_method VARCHAR(50),
    shipping_type VARCHAR(50),
    promo_code VARCHAR(50),
    discount_percent NUMERIC(5, 2),
    gross_amount NUMERIC(12, 2),
    order_amount NUMERIC(12, 2),
    delivery_days SMALLINT,
    customer_rating NUMERIC(3, 1),

    CONSTRAINT orders_pkey
        PRIMARY KEY (order_id),

    CONSTRAINT fk_orders_customers
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
);


-- 4. SESSIONS
CREATE TABLE sessions (
    session_id VARCHAR(20) NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    session_start TIMESTAMP,
    channel VARCHAR(50),
    device VARCHAR(50),
    ab_group VARCHAR(1),
    converted SMALLINT,
    order_id VARCHAR(20),

    CONSTRAINT sessions_pkey
        PRIMARY KEY (session_id),

    CONSTRAINT fk_sessions_customers
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    CONSTRAINT fk_sessions_orders
        FOREIGN KEY (order_id)
        REFERENCES orders(order_id),

    CONSTRAINT chk_sessions_converted
        CHECK (converted IN (0, 1))
);


-- 5. ORDER_ITEMS
CREATE TABLE order_items (
    item_id VARCHAR(20) NOT NULL,
    order_id VARCHAR(20) NOT NULL,
    product_id VARCHAR(20) NOT NULL,
    quantity INTEGER,
    unit_price NUMERIC(10, 2),
    line_amount NUMERIC(12, 2),

    CONSTRAINT order_items_pkey
        PRIMARY KEY (item_id),

    CONSTRAINT fk_order_items_orders
        FOREIGN KEY (order_id)
        REFERENCES orders(order_id),

    CONSTRAINT fk_order_items_products
        FOREIGN KEY (product_id)
        REFERENCES products(product_id)
);


-- =====================================================
-- END OF DATABASE SCHEMA
-- =====================================================
