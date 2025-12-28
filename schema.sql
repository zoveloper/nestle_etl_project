-- 1. Table to store raw data (Matches our CSV)
CREATE TABLE IF NOT EXISTS raw_sales (
    date DATE,
    product TEXT,
    category TEXT,
    quantity INTEGER,
    unit_price DECIMAL(10, 2),
    region TEXT,
    revenue DECIMAL(10, 2)
);

-- 2. Table to store the daily report (We will fill this tomorrow)
CREATE TABLE IF NOT EXISTS daily_sales_summary (
    sales_date DATE,
    total_quantity INTEGER,
    total_revenue DECIMAL(10, 2)
);