# Online Retail Data Engineering Pipeline

## Project Goal
Build an end-to-end data pipeline to clean, transform and analyze online retail sales data.

## Architecture
Raw CSV → Polars ETL → Parquet Storage → DuckDB Analytics → Visualization

## Tools Used
- Python
- Polars (fast ETL)
- DuckDB (analytical SQL engine)
- Pandas (initial exploration)
- Matplotlib (visualization)

## Key Data Engineering Tasks
- Removed null customer records
- Removed duplicate transactions
- Filtered invalid negative quantities/prices
- Created revenue metric
- Built monthly aggregation layer
- Stored optimized parquet dataset

## Business Insights
- Peak revenue observed in Q4
- United Kingdom dominates total revenue
- Top customers generate large portion of sales
- Clear seasonal sales trend detected

## Outcome
Production-style mini data platform ready for analytics usage.