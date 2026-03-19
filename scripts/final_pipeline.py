import polars as pl
import duckdb

# =========================
# STEP 1 — LOAD RAW DATA
# =========================
df = pl.read_csv(
    "data/online_retail.csv",
    schema_overrides={"InvoiceNo": pl.Utf8}
)

# =========================
# STEP 2 — CLEANING
# =========================
df = (
    df
    .drop_nulls(subset=["CustomerID"])
    .unique()
    .filter(pl.col("Quantity") > 0)
    .filter(pl.col("UnitPrice") > 0)
)

# =========================
# STEP 3 — FEATURE ENGINEERING
# =========================
df = df.with_columns(
    (pl.col("Quantity") * pl.col("UnitPrice")).alias("Revenue")
)

df = df.with_columns(
    pl.col("InvoiceDate").str.strptime(pl.Datetime)
)

df = df.with_columns(
    pl.col("InvoiceDate").dt.strftime("%Y-%m").alias("YearMonth")
)

# ⭐ Discount flag (Polars correct way)
df = df.with_columns(
    (pl.col("UnitPrice") < 2).alias("DiscountFlag")
)

# ⭐ Customer total revenue aggregation
customer_rev = (
    df
    .group_by("CustomerID")
    .agg(pl.col("Revenue").sum().alias("CustomerTotalRevenue"))
)

# ⭐ Join back to main dataset
df = df.join(customer_rev, on="CustomerID")

# ⭐ Customer tier segmentation
df = df.with_columns(
    pl.when(pl.col("CustomerTotalRevenue") > 5000)
      .then(pl.lit("High"))
      .when(pl.col("CustomerTotalRevenue") > 1000)
      .then(pl.lit("Medium"))
      .otherwise(pl.lit("Low"))
      .alias("CustomerTier")
)

# =========================
# STEP 4 — SAVE ANALYTICS DATASET
# =========================
df.write_parquet("data/sales_clean.parquet")

print("✅ Clean parquet dataset saved")

# =========================
# STEP 5 — KPI QUERY USING DUCKDB
# =========================
result = duckdb.sql("""
SELECT Country,
       SUM(Revenue) AS total_revenue
FROM 'data/sales_clean.parquet'
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 5
""").df()

print(result)