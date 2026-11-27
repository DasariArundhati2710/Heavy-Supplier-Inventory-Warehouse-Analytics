
import pandas as pd

# Load datasets
headers = pd.read_csv("data/cleaned/sales_orders_header.csv")
lines = pd.read_csv("data/cleaned/sales_orders_lines.csv")
inventory = pd.read_csv("data/cleaned/inventory_master.csv")

# Combine sales headers and sales lines
sales = lines.merge(
    headers[["so_id", "branch_id", "order_date"]],
    on="so_id",
    how="inner"
)

# Convert order date into monthly periods
sales["order_date"] = pd.to_datetime(sales["order_date"])
sales["month"] = sales["order_date"].dt.to_period("M")

# Calculate monthly product demand by branch
monthly_demand = sales.groupby(
    ["product_id", "branch_id", "month"]
)["quantity"].sum().reset_index()

# Use the latest 3 months for forecasting
latest_month = monthly_demand["month"].max()
recent_months = [latest_month - 2, latest_month - 1, latest_month]

recent = monthly_demand[
    monthly_demand["month"].isin(recent_months)
]

forecast = recent.groupby(
    ["product_id", "branch_id"]
)["quantity"].mean().reset_index()

forecast.rename(
    columns={"quantity": "forecast_monthly_demand"},
    inplace=True
)

# Combine forecast with current inventory
result = inventory.merge(
    forecast,
    on=["product_id", "branch_id"],
    how="left"
)

result["forecast_monthly_demand"] = (
    result["forecast_monthly_demand"].fillna(0)
)

# Estimate stock after one month of demand
result["projected_stock"] = (
    result["current_stock"] - result["forecast_monthly_demand"]
)

# Identify reorder requirements
result["reorder_status"] = result.apply(
    lambda row: "Reorder Required"
    if row["projected_stock"] <= row["reorder_level"]
    else "Sufficient Stock",
    axis=1
)

# Save forecast report
result.to_csv(
    "data/cleaned/forecast_reorder_analysis.csv",
    index=False
)

print("FORECASTING & REORDER ANALYSIS")
print("Latest sales month:", latest_month)
print("\nREORDER STATUS")
print(result["reorder_status"].value_counts())

print("\nTOP 10 PRODUCTS BY FORECASTED DEMAND")
print(
    result.sort_values(
        "forecast_monthly_demand", ascending=False
    )[[
        "product_id", "branch_id", "current_stock",
        "forecast_monthly_demand", "projected_stock",
        "reorder_status"
    ]].head(10).to_string(index=False)
)

print("\nSaved: data/cleaned/forecast_reorder_analysis.csv")
