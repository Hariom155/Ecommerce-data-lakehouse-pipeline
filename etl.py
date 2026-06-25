import pandas as pd

df = pd.read_csv("ecommerce_orders_500.csv")

# Remove null values
df = df.dropna()

# Revenue column create
df["revenue"] = df["quantity"] * df["price"]

print("Total Records:", len(df))
print("Total Revenue:", df["revenue"].sum())

df.to_csv("cleaned_orders.csv", index=False)

print("ETL Completed Successfully")