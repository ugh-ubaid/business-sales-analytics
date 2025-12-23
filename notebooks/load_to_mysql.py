import pandas as pd
import mysql.connector

# Load CSV
df = pd.read_csv("C:/Users/ughub/Data_Analyst_Projects/business-sales-analytics/data/cleaned_sales_data.csv")


# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="business_sales"
)

cursor = conn.cursor()

# Optional: create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    order_id INT,
    order_date DATE,
    product VARCHAR(50),
    category VARCHAR(30),
    quantity INT,
    price INT,
    region VARCHAR(20),
    salesperson VARCHAR(20),
    total_sales INT
)
""")

# Insert data
for i, row in df.iterrows():
    cursor.execute("""
    INSERT INTO sales (order_id, order_date, product, category, quantity, price, region, salesperson, total_sales)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, tuple(row))

# Commit and close
conn.commit()
cursor.close()
conn.close()

print("Data inserted successfully!")
