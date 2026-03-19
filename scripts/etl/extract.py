import polars as pl

def extract_data(path: str) -> pl.DataFrame:
    df = pl.read_csv(
        path,
        schema_overrides={"InvoiceNo": pl.Utf8}
    )
    return df