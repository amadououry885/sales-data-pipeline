import duckdb

con = duckdb.connect()

query = """
SELECT Country,
       SUM(Revenue) AS total_revenue
FROM read_csv_auto('data/online_retail_cleaned.csv')
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10
"""

result = con.execute(query).fetchdf()

print(result)