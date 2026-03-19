import polars as pl

def transform_data(df: pl.DataFrame) -> pl.DataFrame:

    df = df.drop_nulls(subset=["CustomerID"])
    df = df.unique()
    df = df.filter(pl.col("Quantity") > 0)
    df = df.filter(pl.col("UnitPrice") > 0)

    df = df.with_columns(
        (pl.col("Quantity") * pl.col("UnitPrice")).alias("Revenue")
    )

    df = df.with_columns(
        pl.col("InvoiceDate").str.strptime(pl.Datetime)
    )

    df = df.with_columns(
        pl.col("InvoiceDate").dt.strftime("%Y-%m").alias("YearMonth")
    )

    df = df.with_columns(
        (pl.col("UnitPrice") < 2).alias("DiscountFlag")
    )

    return df