# Business Sales & Performance Analytics

## Project Overview
This project analyzes sales data to derive actionable business insights. The goal is to understand revenue trends, top-performing categories, regional performance, and monthly sales patterns. The project is designed as an **end-to-end data analytics workflow** using Python, SQL, and Excel.

---

## Tools & Technologies Used
- **Python**: Pandas, Matplotlib, Seaborn — for data cleaning, EDA, and visualization  
- **MySQL**: For storing and querying data, calculating KPIs  
- **Excel**: Pivot tables and dashboards for interactive visualization  
- **CSV**: Data source (`raw_sales_data.csv` & `cleaned_sales_data.csv`)  

---

## Project Workflow

### 1️⃣ Data Cleaning & Exploration (Python)
- Loaded raw sales data using Pandas
- Converted `order_date` to datetime format
- Calculated `total_sales` = quantity × price
- Performed exploratory data analysis (EDA)  
- Generated charts for insights like revenue trends and category performance

**File:** `notebooks/sales_analysis.ipynb`  

---

### 2️⃣ KPI Analysis (MySQL)
- Created `sales` table in MySQL
- Inserted cleaned CSV data
- Calculated key business metrics:
  - Total Revenue  
  - Revenue by Category  
  - Revenue by Region  
  - Top Salesperson  
  - Monthly Sales Trend  

**File:** `sql/sales_analysis.sql`  

---

### 3️⃣ Dashboard Visualization (Excel)
- Imported cleaned data into Excel  
- Created **Pivot Tables**:
  - Revenue by Category  
  - Revenue by Region  
  - Monthly Revenue Trend  
- Generated charts:
  - Bar Chart → Revenue by Category  
  - Pie Chart → Revenue by Region  
  - Line Chart → Monthly Revenue Trend  
- Combined charts into a **Dashboard Sheet** for quick insights  

**File:** `excel/sales_dashboard.xlsx`  
**Screenshot:** `images/excel_dashboard.png`  

---

## Key Insights
- **Top Category:** Electronics generated the highest revenue  
- **Top Region:** North region has the largest share of sales  
- **Sales Trend:** Monthly revenue shows an increasing trend  

> These insights can help stakeholders make informed business decisions, optimize sales strategies, and focus on high-performing categories and regions.

---

## How to Run
1. Clone the repository  
2. Open Python notebook (`sales_analysis.ipynb`) and run all cells to explore data  
3. Open MySQL Workbench, create `business_sales` database, and run queries from `sql/sales_analysis.sql`  
4. Open Excel dashboard (`sales_dashboard.xlsx`) to view Pivot Tables and charts  

---

## Outcome
This project demonstrates an **end-to-end data analytics workflow**, combining Python, SQL, and Excel to clean, analyze, and visualize data. It’s **resume-ready** and highlights practical skills in **data manipulation, database querying, and dashboard creation**.

---



