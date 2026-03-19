def load_parquet(df, path: str):
    df.write_parquet(path)