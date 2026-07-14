import pandas as pd

# Load dataset
df = pd.read_csv("DATA/synthetic_online_retail_data.csv")

# Display first rows
print(df.head())

print("\nDataset Information:")
print(df.info())
# Estimate cost components

df["production_cost"] = df["price"] * 0.60

df["distribution_cost"] = df["price"] * 0.10

df["overhead_cost"] = df["price"] * 0.05


# Total Product Cost

df["total_cost"] = (
    df["production_cost"]
    + df["distribution_cost"]
    + df["overhead_cost"]
)


# Recommended Selling Price

df["recommended_price"] = df["total_cost"] * 1.20


print(df.head())
df.to_csv(
    "output/retail_price_estimation_result.csv",
    index=False
)

print("File Saved Successfully")


import numpy as np

# Create competitor pricing

np.random.seed(42)

df["competitor_price"] = (
    df["price"] * np.random.uniform(1.05, 1.20, len(df))
)


# Compare prices

df["price_difference"] = (
    df["competitor_price"] 
    - df["recommended_price"]
)


# Pricing strategy

df["pricing_status"] = np.where(
    df["recommended_price"] < df["competitor_price"],
    "Competitive Price",
    "Higher Than Competitor"
)


print(
    df[
        [
        "product_name",
        "price",
        "competitor_price",
        "recommended_price",
        "pricing_status"
        ]
    ].head()
)


df.to_csv(
    "output/final_retail_price_analysis.csv",
    index=False
)

print("Final Analysis Saved")

import matplotlib.pyplot as plt


# Select first 10 products for comparison

sample = df.head(10)


# Competitor vs Recommended Price Chart

plt.figure(figsize=(10,5))

plt.bar(
    sample["product_name"],
    sample["competitor_price"],
    label="Competitor Price"
)

plt.bar(
    sample["product_name"],
    sample["recommended_price"],
    label="Recommended Price"
)


plt.xticks(rotation=45)

plt.xlabel("Products")

plt.ylabel("Price")

plt.title("Competitor Price vs Recommended Selling Price")

plt.legend()

plt.tight_layout()

plt.savefig(
    "output/charts/competitor_price_comparison.png"
)

plt.show()

