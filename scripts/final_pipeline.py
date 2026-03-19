import polars as pl
import duckdb

# STEP 1 — load raw data
df = pl.read_csv(
    "data/online_retail.csv",
    schema_overrides={"InvoiceNo": pl.Utf8}
)

# STEP 2 — cleaning
df = df.drop_nulls(subset=["CustomerID"])
df = df.unique()
df = df.filter(pl.col("Quantity") > 0)
df = df.filter(pl.col("UnitPrice") > 0)

# STEP 3 — feature engineering
df = df.with_columns(
    (pl.col("Quantity") * pl.col("UnitPrice")).alias("Revenue")
)

df = df.with_columns(
    pl.col("InvoiceDate").str.strptime(pl.Datetime)
)

df = df.with_columns(
    pl.col("InvoiceDate").dt.strftime("%Y-%m").alias("YearMonth")
)

# STEP 4 — save analytics dataset
df.write_parquet("data/sales_clean.parquet")

# add discount flag for orders with unit price less than 2
df["DiscountFlag"] = df["UnitPrice"] < 2


# create customer total revenue
customer_revenue = df.groupby("CustomerID")["Revenue"].transform("sum")

# classify customer tier
df["CustomerTier"] = "Low"
df.loc[customer_revenue > 1000, "CustomerTier"] = "Medium"
df.loc[customer_revenue > 5000, "CustomerTier"] = "High"

print("✅ Clean parquet dataset saved")

# STEP 5 — quick KPI query using DuckDB
result = duckdb.sql("""
SELECT Country,
       SUM(Revenue) AS total_revenue
FROM 'data/sales_clean.parquet'
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 5
""").df()

print(result)