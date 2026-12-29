import pandas as pd

# Load data
df = pd.read_excel("Amazon Sales Data India.xlsx", sheet_name="Sheet1")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# 1. Overall KPIs
total_sales = df["Total_Sales_INR"].sum()
total_profit = df["Profit_INR"].sum()
total_orders = df["Order_ID"].nunique()
total_units = df["Quantity"].sum()
aov = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100

status_counts = df["Order_Status"].value_counts()
delivered = status_counts.get("Delivered", 0)
shipped = status_counts.get("Shipped", 0)
returned = status_counts.get("Returned", 0)
cancelled = status_counts.get("Cancelled", 0)
return_rate = (returned / total_orders) * 100
cancel_rate = (cancelled / total_orders) * 100

kpi_df = pd.DataFrame({
    "Metric": [
        "Total Sales (INR)",
        "Total Profit (INR)",
        "Total Orders",
        "Total Units Sold",
        "Average Order Value (INR)",
        "Profit Margin (%)",
        "Delivered Orders",
        "Shipped Orders",
        "Returned Orders",
        "Cancelled Orders",
        "Return Rate (%)",
        "Cancellation Rate (%)",
    ],
    "Value": [
        round(total_sales, 2),
        round(total_profit, 2),
        int(total_orders),
        int(total_units),
        round(aov, 2),
        round(profit_margin, 2),
        int(delivered),
        int(shipped),
        int(returned),
        int(cancelled),
        round(return_rate, 2),
        round(cancel_rate, 2),
    ],
})

# 2. Monthly Sales & Profit Trend
monthly_df = (
    df.groupby("Month", as_index=False)[["Total_Sales_INR", "Profit_INR"]]
    .sum()
    .sort_values("Month")
)

# 3. Category Performance
cat_df = (
    df.groupby("Category", as_index=False)[
        ["Total_Sales_INR", "Profit_INR", "Quantity"]
    ]
    .sum()
    .sort_values("Total_Sales_INR", ascending=False)
)

# 4. Top 10 Products by Sales
top10_products_df = (
    df.groupby("Product", as_index=False)[["Total_Sales_INR", "Profit_INR"]]
    .sum()
    .sort_values("Total_Sales_INR", ascending=False)
    .head(10)
)

# 5. Order Status Breakdown & Category-wise Returns/Cancellations
status_df = df["Order_Status"].value_counts().reset_index()
status_df.columns = ["Order_Status", "Orders"]

cat_loss_df = (
    df[df["Order_Status"].isin(["Returned", "Cancelled"])]
    .groupby(["Category", "Order_Status"])["Order_ID"]
    .nunique()
    .unstack(fill_value=0)
    .reset_index()
)

# 6. Payment Method Performance
payment_df = (
    df.groupby("Payment_Method", as_index=False)[
        ["Total_Sales_INR", "Profit_INR"]
    ]
    .sum()
    .sort_values("Total_Sales_INR", ascending=False)
)

# 7. Fulfillment Method Performance
fulfillment_df = (
    df.groupby("Fulfillment", as_index=False)[
        ["Total_Sales_INR", "Profit_INR"]
    ]
    .sum()
    .sort_values("Total_Sales_INR", ascending=False)
)

# 8. State-wise Performance
state_df = (
    df.groupby("Ship_State", as_index=False)
    .agg(
        Total_Sales_INR=("Total_Sales_INR", "sum"),
        Profit_INR=("Profit_INR", "sum"),
        Orders=("Order_ID", "nunique"),
    )
    .sort_values("Total_Sales_INR", ascending=False)
)

# Export everything into one Excel workbook
output_file = "Amazon_Summary_For_Dashboard.xlsx"
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    kpi_df.to_excel(writer, sheet_name="KPIs", index=False)
    monthly_df.to_excel(writer, sheet_name="Monthly_Trend", index=False)
    cat_df.to_excel(writer, sheet_name="Category_Perf", index=False)
    top10_products_df.to_excel(writer, sheet_name="Top_10_Products", index=False)
    status_df.to_excel(writer, sheet_name="Order_Status", index=False)
    cat_loss_df.to_excel(writer, sheet_name="Category_Loss", index=False)
    payment_df.to_excel(writer, sheet_name="Payment_Method", index=False)
    fulfillment_df.to_excel(writer, sheet_name="Fulfillment", index=False)
    state_df.to_excel(writer, sheet_name="State_Perf", index=False)
    df.to_excel(writer, sheet_name="Cleaned_Raw_Data", index=False)

print("Done! Created:", output_file)
print("\n--- KEY KPIs ---")
print(kpi_df.to_string(index=False))