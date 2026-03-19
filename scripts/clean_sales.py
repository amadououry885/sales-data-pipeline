import pandas as pd

# STEP 1: load dataset
df = pd.read_csv("data/online_retail.csv")

# STEP 2: show first rows
print(df.head())

# STEP 3: show dataset structure
print(df.info())

# remove rows without customer id
df = df.dropna(subset=["CustomerID"])

# remove duplicates
df = df.drop_duplicates()

# remove negative quantity (returns / cancelled sales)
df = df[df["Quantity"] > 0]

# create revenue column
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

#show shape after cleaning
print("After cleaning shape:", df.shape)

# save cleaned dataset
df.to_csv("data/online_retail_cleaned.csv", index=False)

# remove invalid price rows
df = df[df["UnitPrice"] > 0]

# convert invoice date to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# create month column for reporting
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)

# show final dataset structure
print(df.info())
print("Pipeline finished successfully")


from sqlalchemy import create_engine

# create local sqlite database
engine = create_engine("sqlite:///sales.db")

# load cleaned data into table
df.to_sql("sales_clean", engine, if_exists="replace", index=False)

print("Data loaded into database successfully")
