import duckdb

# Monthly revenue KPI
monthly = duckdb.sql("""
SELECT YearMonth,
       SUM(Revenue) AS monthly_revenue,
       COUNT(DISTINCT CustomerID) AS active_customers,
       SUM(Quantity) AS total_items_sold
FROM 'data/sales_clean.parquet'
GROUP BY YearMonth
ORDER BY YearMonth
""").df()

monthly.to_csv("data/kpi_monthly.csv", index=False)


# Country revenue KPI
country = duckdb.sql("""
SELECT Country,
       SUM(Revenue) AS total_revenue,
       COUNT(DISTINCT CustomerID) AS customers
FROM 'data/sales_clean.parquet'
GROUP BY Country
ORDER BY total_revenue DESC
""").df()

country.to_csv("data/kpi_country.csv", index=False)

print("✅ KPI tables created")