import pandas as pd

# Load all 3 CSV files
df = pd.concat([
    pd.read_csv("data/daily_sales_data_0.csv"),
    pd.read_csv("data/daily_sales_data_1.csv"),
    pd.read_csv("data/daily_sales_data_2.csv")
])

# Step 1 - Filter only Pink Morsel
df = df[df["product"] == "pink morsel"]

# Step 2 - Calculate sales (price x quantity)
df["price"] = df["price"].str.replace("$", "").astype(float)
df["sales"] = df["price"] * df["quantity"]

# Step 3 - Keep only required columns: sales, date, region
result = df[["sales", "date", "region"]]

# Save to output file
result.to_csv("data/output.csv", index=False)

print("Done! output.csv created successfully!")
print(result.head())