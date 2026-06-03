import pandas as pd

df = pd.read_csv("../data/raw_sales.csv")

df["total_amount"] = df["quantity"] * df["price"]

df.to_csv("../data/cleaned_sales.csv", index=False)

print("ETL Process Completed Successfully!")