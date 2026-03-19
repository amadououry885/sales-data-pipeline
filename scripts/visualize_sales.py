import duckdb
import matplotlib.pyplot as plt

# query monthly revenue from parquet
df = duckdb.sql("""
SELECT YearMonth,
       SUM(Revenue) AS monthly_revenue
FROM 'data/sales_clean.parquet'
GROUP BY YearMonth
ORDER BY YearMonth
""").df()

print(df)

# plot chart
plt.figure()
plt.plot(df["YearMonth"], df["monthly_revenue"])
plt.title("Monthly Revenue Trend")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()