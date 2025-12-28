import pandas as pd
import sqlite3

# 1. EXTRACT
print("1. Extracting data...")
df = pd.read_csv('sales_data.csv')

# 2. TRANSFORM (Python)
print("2. Transforming data...")
df = df.dropna()
df['date'] = pd.to_datetime(df['date'])
df['revenue'] = df['quantity'] * df['unit_price']

# 3. LOAD (Raw Data)
print("3. Loading raw data to SQL...")
conn = sqlite3.connect('sales.db')
df.to_sql('raw_sales', conn, if_exists='replace', index=False)

# 4. AGGREGATION (SQL)
print("4. Creating Daily Summary Report...")

# This SQL query groups data by date and sums up the numbers
query = """
CREATE TABLE IF NOT EXISTS daily_sales_summary AS
SELECT 
    date, 
    SUM(quantity) as total_quantity, 
    SUM(revenue) as total_revenue
FROM raw_sales
GROUP BY date;
"""

# Execute the query
conn.execute("DROP TABLE IF EXISTS daily_sales_summary") # Clear old summary if exists
conn.execute(query) # Run the new summary

print("Pipeline Finished! Summary is ready.")
conn.close()