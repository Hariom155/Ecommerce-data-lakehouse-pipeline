import pandas as pd

df = pd.read_csv("/opt/airflow/dags/ecommerce_orders_500.csv")

# Remove null values
df = df.dropna()

# Revenue column create
df["revenue"] = df["quantity"] * df["price"]

print("Total Records:", len(df))
print("Total Revenue:", df["revenue"].sum())

df.to_csv("cleaned_orders.csv", index=False)

print("ETL Completed Successfully")

df.to_parquet("/opt/airflow/dags/orders_silver.parquet", index=False)

print("Silver Layer Created")


# Gold Layer - Category Revenue

gold_df = (
    df.groupby("category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

gold_df.to_csv(
    "/opt/airflow/dags/category_revenue_gold.csv",
    index=False
)

print("Gold Layer Created")