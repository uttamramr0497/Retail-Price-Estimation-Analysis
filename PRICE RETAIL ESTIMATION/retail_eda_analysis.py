import pandas as pd
import matplotlib.pyplot as plt
import os

# Load Dataset
df = pd.read_csv("DATA/synthetic_online_retail_data.csv")

print("Dataset Loaded Successfully")

print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)
# -------------------------------
# Revenue Analysis
# -------------------------------

# Calculate Revenue
df["revenue"] = df["price"] * df["quantity"]

# Key Business Metrics

total_revenue = df["revenue"].sum()

average_order_value = df["revenue"].mean()

total_quantity_sold = df["quantity"].sum()


print("\nRevenue Analysis")

print("Total Revenue:", round(total_revenue, 2))

print("Average Order Value:", round(average_order_value, 2))

print("Total Quantity Sold:", total_quantity_sold)


# Save Summary Report

sales_summary = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Average Order Value",
        "Total Quantity Sold"
    ],
    "Value": [
        total_revenue,
        average_order_value,
        total_quantity_sold
    ]
})


# Create reports folder
os.makedirs("reports", exist_ok=True)

sales_summary.to_csv(
    "reports/sales_summary.csv",
    index=False
)


print("\nSales Summary Saved Successfully")










# -------------------------------
# Category Performance Analysis
# -------------------------------

category_analysis = df.groupby("category_name").agg(
    total_revenue=("revenue", "sum"),
    total_orders=("product_id", "count"),
    total_quantity=("quantity", "sum"),
    average_price=("price", "mean")
).reset_index()


# Sort by highest revenue

category_analysis = category_analysis.sort_values(
    by="total_revenue",
    ascending=False
)


print("\nCategory Performance Analysis")

print(category_analysis)


# Save Report

category_analysis.to_csv(
    "reports/category_analysis.csv",
    index=False
)


print("\nCategory Analysis Saved Successfully")


# Create Chart Folder

os.makedirs("charts", exist_ok=True)


# Revenue Chart

plt.figure(figsize=(8,5))

plt.bar(
    category_analysis["category_name"],
    category_analysis["total_revenue"]
)

plt.xticks(rotation=45)

plt.xlabel("Category")

plt.ylabel("Revenue")

plt.title("Revenue by Category")

plt.tight_layout()

plt.savefig(
    "charts/category_revenue.png"
)

plt.close()


print("Category Revenue Chart Saved")



# -------------------------------
# Top Selling Products Analysis
# -------------------------------

product_analysis = df.groupby("product_name").agg(
    total_quantity=("quantity", "sum"),
    total_revenue=("revenue", "sum"),
    number_of_orders=("product_id", "count"),
    average_price=("price", "mean")
).reset_index()


# Sort by quantity sold

top_products = product_analysis.sort_values(
    by="total_quantity",
    ascending=False
).head(10)


print("\nTop 10 Selling Products")

print(top_products)


# Save Report

top_products.to_csv(
    "reports/top_products.csv",
    index=False
)


print("\nTop Products Report Saved Successfully")


# Create Bar Chart

plt.figure(figsize=(10,5))

plt.bar(
    top_products["product_name"],
    top_products["total_quantity"]
)

plt.xticks(rotation=45)

plt.xlabel("Product")

plt.ylabel("Quantity Sold")

plt.title("Top 10 Selling Products")

plt.tight_layout()

plt.savefig(
    "charts/top_products.png"
)

plt.close()


print("Top Products Chart Saved")




# -------------------------------
# Payment Method Analysis
# -------------------------------

payment_analysis = df.groupby("payment_method").agg(
    total_orders=("product_id", "count"),
    total_revenue=("revenue", "sum"),
    average_order_value=("revenue", "mean")
).reset_index()


# Sort by number of orders

payment_analysis = payment_analysis.sort_values(
    by="total_orders",
    ascending=False
)


print("\nPayment Method Analysis")

print(payment_analysis)


# Save Report

payment_analysis.to_csv(
    "reports/payment_analysis.csv",
    index=False
)


print("\nPayment Analysis Saved Successfully")


# Create Chart

plt.figure(figsize=(7,5))

plt.bar(
    payment_analysis["payment_method"],
    payment_analysis["total_orders"]
)

plt.xlabel("Payment Method")

plt.ylabel("Number of Orders")

plt.title("Customer Payment Preference")

plt.tight_layout()

plt.savefig(
    "charts/payment_analysis.png"
)

plt.close()


print("Payment Analysis Chart Saved")

# -------------------------------
# Customer Demographic Analysis
# -------------------------------

# Average Age

average_age = df["age"].mean()


print("\nCustomer Demographic Analysis")

print("Average Customer Age:", round(average_age, 2))


# Gender Analysis

gender_analysis = df.groupby("gender").agg(
    total_customers=("customer_id", "count"),
    total_revenue=("revenue", "sum")
).reset_index()


print("\nGender Analysis")

print(gender_analysis)


# Save Gender Report

gender_analysis.to_csv(
    "reports/gender_analysis.csv",
    index=False
)


# Age Group Creation

def age_group(age):
    if age <= 30:
        return "18-30"
    elif age <= 45:
        return "31-45"
    elif age <= 60:
        return "46-60"
    else:
        return "60+"


df["age_group"] = df["age"].apply(age_group)


age_analysis = df.groupby("age_group").agg(
    customers=("customer_id", "count"),
    revenue=("revenue", "sum")
).reset_index()


print("\nAge Group Analysis")

print(age_analysis)


# Save Age Report

age_analysis.to_csv(
    "reports/age_group_analysis.csv",
    index=False
)


print("\nCustomer Analysis Reports Saved")


# Age Group Chart

plt.figure(figsize=(7,5))

plt.bar(
    age_analysis["age_group"],
    age_analysis["customers"]
)

plt.xlabel("Age Group")

plt.ylabel("Number of Customers")

plt.title("Customer Distribution by Age Group")

plt.tight_layout()

plt.savefig(
    "charts/customer_age_analysis.png"
)

plt.close()


print("Customer Age Chart Saved")


# -------------------------------
# Monthly Sales Trend Analysis
# -------------------------------

# Convert date column

df["order_date"] = pd.to_datetime(df["order_date"])


# Create month column

df["month"] = df["order_date"].dt.to_period("M").astype(str)


# Monthly Revenue Analysis

monthly_sales = df.groupby("month").agg(
    total_revenue=("revenue", "sum"),
    total_orders=("product_id", "count"),
    total_quantity=("quantity", "sum")
).reset_index()


print("\nMonthly Sales Trend")

print(monthly_sales)


# Save Report

monthly_sales.to_csv(
    "reports/monthly_sales.csv",
    index=False
)


print("\nMonthly Sales Report Saved Successfully")


# Create Sales Trend Chart

plt.figure(figsize=(10,5))

plt.plot(
    monthly_sales["month"],
    monthly_sales["total_revenue"],
    marker="o"
)

plt.xticks(rotation=45)

plt.xlabel("Month")

plt.ylabel("Revenue")

plt.title("Monthly Revenue Trend")

plt.tight_layout()

plt.savefig(
    "charts/monthly_sales_trend.png"
)

plt.close()


print("Monthly Sales Trend Chart Saved")







