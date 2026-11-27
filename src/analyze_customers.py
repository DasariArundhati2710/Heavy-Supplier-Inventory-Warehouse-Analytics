
import pandas as pd

# Load cleaned datasets
customers = pd.read_csv("data/cleaned/customers.csv")
orders = pd.read_csv("data/cleaned/sales_orders_header.csv")

# Calculate customer order details
customer_summary = orders.groupby("customer_id").agg(
    total_orders=("so_id", "count"),
    total_revenue=("grand_total", "sum"),
    average_order_value=("grand_total", "mean")
).reset_index()

# Combine with customer information
customer_summary = customer_summary.merge(
    customers,
    on="customer_id",
    how="left"
)

# Sort customers by revenue
customer_summary = customer_summary.sort_values(
    "total_revenue", ascending=False
)

# Display top 10 customers
print("TOP 10 CUSTOMERS BY REVENUE")
print(customer_summary[
    ["customer_id", "customer_type", "city",
     "total_orders", "total_revenue", "average_order_value"]
].head(10).to_string(index=False))

# Customer type analysis
print("\nCUSTOMER TYPE SUMMARY")
print(customer_summary.groupby("customer_type").agg(
    customer_count=("customer_id", "count"),
    total_revenue=("total_revenue", "sum")
).reset_index().to_string(index=False))

# Save report
customer_summary.to_csv(
    "data/cleaned/customer_analysis.csv", index=False
)

print("\nSaved: data/cleaned/customer_analysis.csv")
