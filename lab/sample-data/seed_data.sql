-- Seed Data for Retail Sales Data Warehouse
-- Generates realistic sample data for migration lab exercises

-- ============================================
-- DIM_DATE: 2022-01-01 to 2025-12-31
-- ============================================
INSERT INTO dim_date (date_key, day_of_week, day_of_week_num, day_of_month, week_of_year,
                      month_number, month_name, quarter_number, quarter_name, year,
                      fiscal_year, fiscal_quarter, is_weekend, is_holiday)
SELECT
    d::date AS date_key,
    TO_CHAR(d, 'Day') AS day_of_week,
    EXTRACT(DOW FROM d)::integer AS day_of_week_num,
    EXTRACT(DAY FROM d)::integer AS day_of_month,
    EXTRACT(WEEK FROM d)::integer AS week_of_year,
    EXTRACT(MONTH FROM d)::integer AS month_number,
    TO_CHAR(d, 'Month') AS month_name,
    EXTRACT(QUARTER FROM d)::integer AS quarter_number,
    'Q' || EXTRACT(QUARTER FROM d)::text AS quarter_name,
    EXTRACT(YEAR FROM d)::integer AS year,
    CASE WHEN EXTRACT(MONTH FROM d) >= 7
         THEN EXTRACT(YEAR FROM d)::integer + 1
         ELSE EXTRACT(YEAR FROM d)::integer
    END AS fiscal_year,
    CASE
        WHEN EXTRACT(MONTH FROM d) BETWEEN 7 AND 9 THEN 1
        WHEN EXTRACT(MONTH FROM d) BETWEEN 10 AND 12 THEN 2
        WHEN EXTRACT(MONTH FROM d) BETWEEN 1 AND 3 THEN 3
        ELSE 4
    END AS fiscal_quarter,
    EXTRACT(DOW FROM d) IN (0, 6) AS is_weekend,
    FALSE AS is_holiday
FROM generate_series('2022-01-01'::date, '2025-12-31'::date, '1 day'::interval) d;

-- Mark holidays
UPDATE dim_date SET is_holiday = TRUE
WHERE (month_number = 1 AND day_of_month = 1)       -- New Year
   OR (month_number = 7 AND day_of_month = 4)        -- Independence Day
   OR (month_number = 12 AND day_of_month = 25)      -- Christmas
   OR (month_number = 11 AND day_of_week = 'Thursday' AND day_of_month BETWEEN 22 AND 28); -- Thanksgiving approx

-- ============================================
-- DIM_PRODUCT: 50 products across 5 categories
-- ============================================
INSERT INTO dim_product (product_id, product_name, subcategory, category, brand, unit_cost, unit_price) VALUES
-- Electronics
('PROD-001', 'Wireless Mouse', 'Peripherals', 'Electronics', 'TechBrand', 8.50, 24.99),
('PROD-002', 'Mechanical Keyboard', 'Peripherals', 'Electronics', 'TechBrand', 25.00, 79.99),
('PROD-003', 'USB-C Hub', 'Peripherals', 'Electronics', 'ConnectPro', 12.00, 39.99),
('PROD-004', '27" Monitor', 'Displays', 'Electronics', 'ViewMax', 150.00, 349.99),
('PROD-005', '24" Monitor', 'Displays', 'Electronics', 'ViewMax', 110.00, 249.99),
('PROD-006', 'Webcam HD', 'Peripherals', 'Electronics', 'ConnectPro', 15.00, 49.99),
('PROD-007', 'Bluetooth Speaker', 'Audio', 'Electronics', 'SoundWave', 20.00, 59.99),
('PROD-008', 'Noise-Cancel Headphones', 'Audio', 'Electronics', 'SoundWave', 45.00, 149.99),
('PROD-009', 'Wireless Earbuds', 'Audio', 'Electronics', 'SoundWave', 18.00, 69.99),
('PROD-010', 'Laptop Stand', 'Accessories', 'Electronics', 'DeskGear', 10.00, 34.99),
-- Furniture
('PROD-011', 'Ergonomic Office Chair', 'Chairs', 'Furniture', 'ComfortPlus', 120.00, 399.99),
('PROD-012', 'Standing Desk', 'Desks', 'Furniture', 'DeskGear', 200.00, 599.99),
('PROD-013', 'L-Shaped Desk', 'Desks', 'Furniture', 'DeskGear', 150.00, 449.99),
('PROD-014', 'Bookshelf', 'Storage', 'Furniture', 'HomeStyle', 60.00, 179.99),
('PROD-015', 'Filing Cabinet', 'Storage', 'Furniture', 'HomeStyle', 40.00, 129.99),
('PROD-016', 'Conference Table', 'Tables', 'Furniture', 'OfficePro', 300.00, 899.99),
('PROD-017', 'Guest Chair', 'Chairs', 'Furniture', 'ComfortPlus', 45.00, 149.99),
('PROD-018', 'Monitor Arm', 'Accessories', 'Furniture', 'DeskGear', 25.00, 79.99),
('PROD-019', 'Desk Lamp', 'Lighting', 'Furniture', 'HomeStyle', 12.00, 44.99),
('PROD-020', 'Whiteboard', 'Office Equipment', 'Furniture', 'OfficePro', 35.00, 99.99),
-- Office Supplies
('PROD-021', 'Copy Paper (Ream)', 'Paper', 'Office Supplies', 'PaperCo', 3.00, 8.99),
('PROD-022', 'Sticky Notes (12-pack)', 'Paper', 'Office Supplies', 'PaperCo', 2.50, 7.99),
('PROD-023', 'Ballpoint Pens (Box)', 'Writing', 'Office Supplies', 'WriteFine', 3.00, 9.99),
('PROD-024', 'Highlighters (Set)', 'Writing', 'Office Supplies', 'WriteFine', 2.00, 6.99),
('PROD-025', 'Binder Clips (Box)', 'Fasteners', 'Office Supplies', 'OfficePro', 1.50, 4.99),
('PROD-026', 'Stapler', 'Fasteners', 'Office Supplies', 'OfficePro', 3.50, 12.99),
('PROD-027', 'Tape Dispenser', 'Fasteners', 'Office Supplies', 'OfficePro', 2.00, 7.99),
('PROD-028', 'Scissors', 'Tools', 'Office Supplies', 'OfficePro', 2.50, 8.99),
('PROD-029', 'Paper Shredder', 'Tools', 'Office Supplies', 'OfficePro', 30.00, 89.99),
('PROD-030', 'Label Maker', 'Tools', 'Office Supplies', 'OfficePro', 15.00, 39.99),
-- Clothing
('PROD-031', 'Polo Shirt', 'Tops', 'Clothing', 'WorkWear', 8.00, 29.99),
('PROD-032', 'Dress Shirt', 'Tops', 'Clothing', 'WorkWear', 12.00, 44.99),
('PROD-033', 'Blazer', 'Outerwear', 'Clothing', 'WorkWear', 35.00, 129.99),
('PROD-034', 'Khaki Pants', 'Bottoms', 'Clothing', 'WorkWear', 10.00, 39.99),
('PROD-035', 'Dress Shoes', 'Footwear', 'Clothing', 'StepRight', 25.00, 89.99),
('PROD-036', 'Belt', 'Accessories', 'Clothing', 'StepRight', 5.00, 24.99),
('PROD-037', 'Tie', 'Accessories', 'Clothing', 'WorkWear', 4.00, 19.99),
('PROD-038', 'Cardigan', 'Tops', 'Clothing', 'WorkWear', 15.00, 54.99),
('PROD-039', 'Rain Jacket', 'Outerwear', 'Clothing', 'WorkWear', 20.00, 79.99),
('PROD-040', 'Safety Vest', 'Safety', 'Clothing', 'SafeGear', 6.00, 19.99),
-- Food & Beverage
('PROD-041', 'Coffee Beans (1lb)', 'Coffee', 'Food & Beverage', 'BrewCo', 5.00, 14.99),
('PROD-042', 'Tea Variety Pack', 'Tea', 'Food & Beverage', 'BrewCo', 3.00, 9.99),
('PROD-043', 'Granola Bars (Box)', 'Snacks', 'Food & Beverage', 'SnackTime', 2.50, 7.99),
('PROD-044', 'Trail Mix', 'Snacks', 'Food & Beverage', 'SnackTime', 3.00, 8.99),
('PROD-045', 'Bottled Water (Case)', 'Beverages', 'Food & Beverage', 'HydraPure', 4.00, 11.99),
('PROD-046', 'Energy Drinks (12-pack)', 'Beverages', 'Food & Beverage', 'HydraPure', 8.00, 19.99),
('PROD-047', 'Protein Bars (Box)', 'Snacks', 'Food & Beverage', 'SnackTime', 5.00, 14.99),
('PROD-048', 'Instant Oatmeal', 'Breakfast', 'Food & Beverage', 'SnackTime', 2.00, 5.99),
('PROD-049', 'K-Cup Pods (Box)', 'Coffee', 'Food & Beverage', 'BrewCo', 6.00, 16.99),
('PROD-050', 'Sparkling Water (Case)', 'Beverages', 'Food & Beverage', 'HydraPure', 5.00, 13.99);

-- ============================================
-- DIM_STORE: 20 stores across 4 regions
-- ============================================
INSERT INTO dim_store (store_id, store_name, store_type, street_address, city, state, zip_code, region, open_date, square_footage, manager_name) VALUES
-- East Region
('STR-001', 'New York Flagship', 'Flagship', '350 5th Ave', 'New York', 'New York', '10118', 'East', '2015-03-15', 25000, 'Sarah Johnson'),
('STR-002', 'Boston Downtown', 'Standard', '100 Federal St', 'Boston', 'Massachusetts', '02110', 'East', '2016-06-01', 12000, 'Michael Chen'),
('STR-003', 'Philadelphia Center', 'Standard', '1500 Market St', 'Philadelphia', 'Pennsylvania', '19102', 'East', '2017-01-20', 10000, 'Lisa Park'),
('STR-004', 'Miami Beach', 'Standard', '200 Collins Ave', 'Miami', 'Florida', '33139', 'East', '2018-09-10', 15000, 'Carlos Rivera'),
('STR-005', 'Atlanta Midtown', 'Outlet', '1100 Peachtree St', 'Atlanta', 'Georgia', '30309', 'East', '2019-04-05', 8000, 'David Williams'),
-- West Region
('STR-006', 'San Francisco Union Sq', 'Flagship', '333 Post St', 'San Francisco', 'California', '94108', 'West', '2015-07-22', 22000, 'Jennifer Lee'),
('STR-007', 'Los Angeles Beverly', 'Standard', '9500 Wilshire Blvd', 'Los Angeles', 'California', '90212', 'West', '2016-02-14', 18000, 'Robert Kim'),
('STR-008', 'Seattle Pike Place', 'Standard', '85 Pike St', 'Seattle', 'Washington', '98101', 'West', '2017-08-30', 11000, 'Amanda Torres'),
('STR-009', 'Portland Pearl', 'Outlet', '1000 NW Lovejoy St', 'Portland', 'Oregon', '97209', 'West', '2019-11-15', 7500, 'James Wilson'),
('STR-010', 'Denver LoDo', 'Standard', '1600 Wazee St', 'Denver', 'Colorado', '80202', 'West', '2020-05-20', 9500, 'Maria Gonzalez'),
-- Central Region
('STR-011', 'Chicago Loop', 'Flagship', '111 N State St', 'Chicago', 'Illinois', '60602', 'Central', '2015-01-10', 20000, 'Thomas Brown'),
('STR-012', 'Dallas Uptown', 'Standard', '2200 McKinney Ave', 'Dallas', 'Texas', '75201', 'Central', '2016-10-01', 14000, 'Rachel Adams'),
('STR-013', 'Houston Galleria', 'Standard', '5085 Westheimer Rd', 'Houston', 'Texas', '77056', 'Central', '2017-06-15', 13000, 'Steven Martinez'),
('STR-014', 'Minneapolis Nicollet', 'Standard', '700 Nicollet Mall', 'Minneapolis', 'Minnesota', '55402', 'Central', '2018-03-25', 10000, 'Emily Clark'),
('STR-015', 'Detroit Renaissance', 'Outlet', '300 Renaissance Ctr', 'Detroit', 'Michigan', '48243', 'Central', '2020-01-08', 7000, 'Kevin Thompson'),
-- South Region
('STR-016', 'Nashville Broadway', 'Standard', '200 Broadway', 'Nashville', 'Tennessee', '37201', 'South', '2016-08-12', 11000, 'Patricia White'),
('STR-017', 'Charlotte Uptown', 'Standard', '401 S Tryon St', 'Charlotte', 'North Carolina', '28202', 'South', '2017-04-20', 12000, 'Christopher Davis'),
('STR-018', 'New Orleans French Qtr', 'Standard', '500 Royal St', 'New Orleans', 'Louisiana', '70130', 'South', '2018-11-01', 9000, 'Nicole Taylor'),
('STR-019', 'Austin Downtown', 'Standard', '600 Congress Ave', 'Austin', 'Texas', '78701', 'South', '2019-07-15', 10500, 'Daniel Anderson'),
('STR-020', 'Raleigh Research', 'Outlet', '201 Fayetteville St', 'Raleigh', 'North Carolina', '27601', 'South', '2021-02-28', 6500, 'Michelle Harris');

-- ============================================
-- DIM_CUSTOMER: 200 customers across 4 segments
-- ============================================
INSERT INTO dim_customer (customer_id, first_name, last_name, email, segment, city, state, region, registration_date)
SELECT
    'CUST-' || LPAD(n::text, 4, '0'),
    (ARRAY['James','Mary','John','Patricia','Robert','Jennifer','Michael','Linda',
           'William','Elizabeth','David','Barbara','Richard','Susan','Joseph','Jessica',
           'Thomas','Sarah','Charles','Karen'])[1 + (n % 20)],
    (ARRAY['Smith','Johnson','Williams','Brown','Jones','Garcia','Miller','Davis',
           'Rodriguez','Martinez','Hernandez','Lopez','Gonzalez','Wilson','Anderson',
           'Thomas','Taylor','Moore','Jackson','Martin'])[1 + ((n * 7) % 20)],
    'customer' || n || '@example.com',
    (ARRAY['Consumer','Corporate','Small Business','Enterprise'])[1 + (n % 4)],
    (ARRAY['New York','Boston','Chicago','Dallas','San Francisco','Seattle','Miami',
           'Atlanta','Denver','Portland'])[1 + (n % 10)],
    (ARRAY['New York','Massachusetts','Illinois','Texas','California','Washington',
           'Florida','Georgia','Colorado','Oregon'])[1 + (n % 10)],
    (ARRAY['East','East','Central','Central','West','West','East','East','West','West'])[1 + (n % 10)],
    '2020-01-01'::date + (n * 3 || ' days')::interval
FROM generate_series(1, 200) n;

-- ============================================
-- FACT_SALES: ~50,000 transactions (2022-2025)
-- ============================================
INSERT INTO fact_sales (order_id, order_line, date_key, product_key, store_key, customer_key,
                        quantity, unit_price, revenue, cogs, discount_amount, tax_amount)
SELECT
    'ORD-' || LPAD(((n - 1) / 3 + 1)::text, 6, '0') AS order_id,
    ((n - 1) % 3 + 1) AS order_line,
    ('2022-01-01'::date + ((n * 17) % 1461 || ' days')::interval)::date AS date_key,
    (1 + (n * 13) % 50) AS product_key,
    (1 + (n * 7) % 20) AS store_key,
    (1 + (n * 11) % 200) AS customer_key,
    (1 + (n * 3) % 10) AS quantity,
    p.unit_price,
    ROUND((1 + (n * 3) % 10) * p.unit_price * (1 - (n % 20) * 0.005), 2) AS revenue,
    ROUND((1 + (n * 3) % 10) * p.unit_cost, 2) AS cogs,
    ROUND((1 + (n * 3) % 10) * p.unit_price * (n % 20) * 0.005, 2) AS discount_amount,
    ROUND((1 + (n * 3) % 10) * p.unit_price * 0.07, 2) AS tax_amount
FROM generate_series(1, 50000) n
JOIN dim_product p ON p.product_key = (1 + (n * 13) % 50);

-- ============================================
-- FACT_INVENTORY: Daily snapshots for 2024
-- ============================================
INSERT INTO fact_inventory (date_key, product_key, store_key, quantity_on_hand, quantity_on_order, reorder_point, days_of_supply)
SELECT
    d.date_key,
    p.product_key,
    s.store_key,
    ABS((EXTRACT(DOY FROM d.date_key)::int * p.product_key * s.store_key) % 500) AS quantity_on_hand,
    ABS((EXTRACT(DOY FROM d.date_key)::int * p.product_key) % 100) AS quantity_on_order,
    20 + (p.product_key % 30) AS reorder_point,
    ROUND((ABS((EXTRACT(DOY FROM d.date_key)::int * p.product_key * s.store_key) % 500)::numeric / GREATEST(1, (p.product_key % 10 + 1))), 1) AS days_of_supply
FROM dim_date d
CROSS JOIN dim_product p
CROSS JOIN dim_store s
WHERE d.date_key BETWEEN '2024-01-01' AND '2024-01-07'
  AND p.product_key <= 10
  AND s.store_key <= 5;
