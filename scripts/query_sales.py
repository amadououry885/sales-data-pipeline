import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///sales.db")

query = """
SELECT Country,
       AVG(Revenue) AS avg_order_value
FROM sales_clean
GROUP BY Country
ORDER BY avg_order_value DESC
LIMIT 10
"""

df = pd.read_sql(query, engine)

print(df)