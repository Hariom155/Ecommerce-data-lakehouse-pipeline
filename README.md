\# E-Commerce Data Lakehouse Pipeline



\## Project Overview



Built an end-to-end Data Engineering pipeline using Apache Airflow, Docker, Pandas and Parquet.



\## Architecture



Raw Layer (CSV)

↓

Airflow DAG

↓

ETL Processing

↓

Silver Layer (Parquet)

↓

Gold Layer (Business Metrics)



\## Tech Stack



\* Apache Airflow

\* Docker

\* Python

\* Pandas

\* Parquet

\* AWS S3

\* Databricks

\* SQL



\## Features



\* Automated ETL using Airflow

\* Revenue calculation

\* Silver Layer generation

\* Gold Layer business metrics

\* Category-wise revenue reporting



\## Output



\* cleaned\_orders.csv

\* orders\_silver.parquet

\* category\_revenue\_gold.csv



