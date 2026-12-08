import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

df = pd.read_csv("../data/retail_sales.csv")
print(df.head())
df.info()
print(df.describe())
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()
print("\nDuplicate Records:")
print(df.duplicated().sum())

df["Date"] = pd.to_datetime(df["Date"])

df["Revenue"] = df["Quantity"] * df["Unit_Price"]
print(df[["Quantity", "Unit_Price", "Revenue","Product"]])
total_revenue = df["Revenue"].sum()
print("Total Revenue: $", total_revenue)
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)
average_revenue = df["Revenue"].mean()
print("Average Revenue per Transaction: $", average_revenue)
highest_order = df.loc[df["Revenue"].idxmax()]

print("Highest Revenue Order:")
print(highest_order)
category_revenue = df.groupby("Category")["Revenue"].sum()

print(category_revenue)


category_profit = df.groupby("Category")["Profit"].sum()

print(category_profit)
category_analysis = df.groupby("Category")["Revenue"].agg(
    ["sum", "mean", "max"]
)

print(category_analysis)
region_profit = df.groupby("Region")["Profit"].sum()
print(region_profit)

region_revenue = df.groupby("Region")["Revenue"].sum()

print(region_revenue)

category_quantity = df.groupby("Category")["Quantity"].sum()
print(category_quantity)

region_average_profit = df.groupby("Region")["Profit"].mean()
print(region_average_profit)

product_revenue = df.groupby("Product")["Revenue"].sum()



print(product_revenue)
product_quantity = df.groupby("Product")["Quantity"].sum()

print(product_quantity)
product_profit = df.groupby("Product")["Profit"].sum()

print(product_profit)

df["Month"] = df["Date"].dt.month_name()
print(df[["Date", "Month"]])

df["Month"] = df["Date"].dt.to_period("M")

monthly_revenue = df.groupby("Month")["Revenue"].sum()

print(monthly_revenue)
best_month = monthly_revenue.idxmax()
worst_month = monthly_revenue.idxmin()
print("Best Month:", best_month)
print("Worst Month:", worst_month)


monthly_revenue.plot(
    kind="line",
    marker="o",
    figsize=(10, 5)
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.grid(True)

plt.savefig("../charts/monthly_revenue.png")
plt.show()

monthly_profit = df.groupby("Month")["Profit"].sum()
print(monthly_profit)

best_profit_month = monthly_profit.idxmax()
print("Best Profit Month:", best_profit_month)
monthly_profit.plot(
    kind="bar",
    color="orange",
    figsize=(10, 5)
)
plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Profit (₹)")
plt.grid(axis="y")
plt.savefig("../charts/monthly_profit.png")
plt.show()

region_quantity = df.groupby("Region")["Quantity"].sum()

print(region_quantity)
best_revenue_region = region_revenue.idxmax()
best_profit_region = region_profit.idxmax()

print("Highest Revenue Region:", best_revenue_region)
print("Highest Profit Region:", best_profit_region)
region_revenue.plot(
    kind="bar",
    color="green",
    figsize=(10, 5)
    
    )
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (₹)")
plt.grid(axis="y")
plt.savefig("../charts/region_revenue.png") 
plt.show()

region_profit.plot(kind="bar", color="blue", figsize=(10, 5))
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit (₹)")
plt.grid(axis="y")
plt.savefig("../charts/region_profit.png")
plt.show()
total_profit = df["Profit"].sum()

print("Total Profit:", total_profit)
revenue_contribution = (
    product_revenue / total_revenue
) * 100

print(revenue_contribution)
def order_status(revenue):
    if revenue >= 50000:
        return "High Revenue"
    else:
        return "Low Revenue"

df["Order_Status"] = df["Revenue"].apply(order_status)

print(df[["Order_ID", "Revenue", "Order_Status"]])
print("\n========== BUSINESS SUMMARY ==========")

print("Total Revenue:", total_revenue)
print("Total Profit:", total_profit)

print("Profit Margin:",
      round((total_profit / total_revenue) * 100, 2), "%")

print("Best Revenue Product:",
      product_revenue.idxmax())

print("Best Profit Product:",
      product_profit.idxmax())

print("Best Revenue Region:",
      region_revenue.idxmax())
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. Category-wise Revenue
category_revenue.plot(
    kind="bar",
    ax=axes[0, 0],
    title="Revenue by Category"
)

# 2. Region-wise Profit
region_profit.plot(
    kind="bar",
    ax=axes[0, 1],
    title="Profit by Region"
)

# 3. Product-wise Revenue
product_revenue.plot(
    kind="bar",
    ax=axes[1, 0],
    title="Revenue by Product"
)

# 4. Monthly Revenue
monthly_revenue.plot(
    kind="line",
    marker="o",
    ax=axes[1, 1],
    title="Monthly Revenue Trend"
)

fig.suptitle("Retail Sales Analytics Dashboard", fontsize=16)

plt.tight_layout()

plt.savefig("../charts/sales_dashboard.png")

plt.show()
print("Best Revenue Month:", monthly_revenue.idxmax())
print("Best Revenue Region:", region_revenue.idxmax())
print("Best Revenue Product:", product_revenue.idxmax())
print("Best Profit Product:", product_profit.idxmax())