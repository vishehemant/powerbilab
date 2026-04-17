-- Retail Sales Data Warehouse Schema
-- Used for MicroStrategy to Power BI Migration Lab

-- ============================================
-- DIMENSION TABLES
-- ============================================

CREATE TABLE IF NOT EXISTS dim_date (
    date_key         DATE PRIMARY KEY,
    day_of_week      VARCHAR(10) NOT NULL,
    day_of_week_num  INTEGER NOT NULL,
    day_of_month     INTEGER NOT NULL,
    week_of_year     INTEGER NOT NULL,
    month_number     INTEGER NOT NULL,
    month_name       VARCHAR(15) NOT NULL,
    quarter_number   INTEGER NOT NULL,
    quarter_name     VARCHAR(5) NOT NULL,
    year             INTEGER NOT NULL,
    fiscal_year      INTEGER NOT NULL,
    fiscal_quarter   INTEGER NOT NULL,
    is_weekend       BOOLEAN NOT NULL DEFAULT FALSE,
    is_holiday       BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS dim_product (
    product_key      SERIAL PRIMARY KEY,
    product_id       VARCHAR(20) NOT NULL UNIQUE,
    product_name     VARCHAR(100) NOT NULL,
    subcategory      VARCHAR(50) NOT NULL,
    category         VARCHAR(50) NOT NULL,
    brand            VARCHAR(50),
    unit_cost        NUMERIC(10,2),
    unit_price       NUMERIC(10,2),
    is_active        BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS dim_store (
    store_key        SERIAL PRIMARY KEY,
    store_id         VARCHAR(10) NOT NULL UNIQUE,
    store_name       VARCHAR(100) NOT NULL,
    store_type       VARCHAR(30) NOT NULL,
    street_address   VARCHAR(200),
    city             VARCHAR(50) NOT NULL,
    state            VARCHAR(50) NOT NULL,
    zip_code         VARCHAR(10),
    region           VARCHAR(20) NOT NULL,
    country          VARCHAR(50) NOT NULL DEFAULT 'United States',
    open_date        DATE,
    square_footage   INTEGER,
    manager_name     VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS dim_customer (
    customer_key     SERIAL PRIMARY KEY,
    customer_id      VARCHAR(20) NOT NULL UNIQUE,
    first_name       VARCHAR(50) NOT NULL,
    last_name        VARCHAR(50) NOT NULL,
    email            VARCHAR(100),
    segment          VARCHAR(30) NOT NULL,
    city             VARCHAR(50),
    state            VARCHAR(50),
    region           VARCHAR(20),
    registration_date DATE,
    is_active        BOOLEAN NOT NULL DEFAULT TRUE
);

-- ============================================
-- FACT TABLES
-- ============================================

CREATE TABLE IF NOT EXISTS fact_sales (
    sale_id          SERIAL PRIMARY KEY,
    order_id         VARCHAR(20) NOT NULL,
    order_line       INTEGER NOT NULL,
    date_key         DATE NOT NULL REFERENCES dim_date(date_key),
    product_key      INTEGER NOT NULL REFERENCES dim_product(product_key),
    store_key        INTEGER NOT NULL REFERENCES dim_store(store_key),
    customer_key     INTEGER NOT NULL REFERENCES dim_customer(customer_key),
    quantity         INTEGER NOT NULL,
    unit_price       NUMERIC(10,2) NOT NULL,
    revenue          NUMERIC(12,2) NOT NULL,
    cogs             NUMERIC(12,2) NOT NULL,
    discount_amount  NUMERIC(10,2) NOT NULL DEFAULT 0,
    tax_amount       NUMERIC(10,2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS fact_inventory (
    inventory_id     SERIAL PRIMARY KEY,
    date_key         DATE NOT NULL REFERENCES dim_date(date_key),
    product_key      INTEGER NOT NULL REFERENCES dim_product(product_key),
    store_key        INTEGER NOT NULL REFERENCES dim_store(store_key),
    quantity_on_hand INTEGER NOT NULL,
    quantity_on_order INTEGER NOT NULL DEFAULT 0,
    reorder_point    INTEGER NOT NULL DEFAULT 10,
    days_of_supply   NUMERIC(5,1)
);

-- ============================================
-- INDEXES
-- ============================================

CREATE INDEX IF NOT EXISTS idx_fact_sales_date ON fact_sales(date_key);
CREATE INDEX IF NOT EXISTS idx_fact_sales_product ON fact_sales(product_key);
CREATE INDEX IF NOT EXISTS idx_fact_sales_store ON fact_sales(store_key);
CREATE INDEX IF NOT EXISTS idx_fact_sales_customer ON fact_sales(customer_key);
CREATE INDEX IF NOT EXISTS idx_fact_sales_order ON fact_sales(order_id);

CREATE INDEX IF NOT EXISTS idx_fact_inventory_date ON fact_inventory(date_key);
CREATE INDEX IF NOT EXISTS idx_fact_inventory_product ON fact_inventory(product_key);
CREATE INDEX IF NOT EXISTS idx_fact_inventory_store ON fact_inventory(store_key);

-- ============================================
-- VIEWS (common reporting views)
-- ============================================

CREATE OR REPLACE VIEW v_sales_summary AS
SELECT
    dd.year,
    dd.quarter_name,
    dd.month_name,
    dd.month_number,
    dp.category,
    dp.subcategory,
    ds.region,
    ds.state,
    dc.segment,
    COUNT(DISTINCT fs.order_id)    AS order_count,
    SUM(fs.quantity)               AS total_quantity,
    SUM(fs.revenue)                AS total_revenue,
    SUM(fs.cogs)                   AS total_cogs,
    SUM(fs.revenue - fs.cogs)      AS gross_profit,
    SUM(fs.discount_amount)        AS total_discount,
    CASE
        WHEN SUM(fs.revenue) = 0 THEN 0
        ELSE ROUND(SUM(fs.revenue - fs.cogs) / SUM(fs.revenue) * 100, 2)
    END AS gross_margin_pct
FROM fact_sales fs
JOIN dim_date dd ON fs.date_key = dd.date_key
JOIN dim_product dp ON fs.product_key = dp.product_key
JOIN dim_store ds ON fs.store_key = ds.store_key
JOIN dim_customer dc ON fs.customer_key = dc.customer_key
GROUP BY
    dd.year, dd.quarter_name, dd.month_name, dd.month_number,
    dp.category, dp.subcategory,
    ds.region, ds.state,
    dc.segment;
