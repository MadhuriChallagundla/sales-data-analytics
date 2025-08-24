# Sales Data Analytics - Superstore Dataset
import pandas as pd
import matplotlib.pyplot as plt

# -------------------- Load the dataset --------------------
# Change the path if needed (best to keep file on Desktop for simplicity)
file_path = r"C:\Users\madhu\Desktop\Superstore.csv"

try:
    df = pd.read_csv(file_path, encoding="latin-1")  # latin-1 handles special characters
except FileNotFoundError:
    print("❌ File not found. Please check the path.")
    exit()
except PermissionError:
    print("❌ Permission denied. Try moving the file to Desktop or renaming it.")
    exit()

# -------------------- Basic Info --------------------
print("\nFirst 5 rows of data:\n", df.head())
print("\nData Summary:\n", df.describe(include="all"))

# -------------------- KPIs --------------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()

print("\n📊 KPIs:")
print(f"Total Sales   : {total_sales:,.2f}")
print(f"Total Profit  : {total_profit:,.2f}")
print(f"Total Quantity: {total_quantity:,}")

# -------------------- Sales by Category --------------------
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("\nSales by Category:\n", category_sales)

category_sales.plot(kind="bar", title="Sales by Category", ylabel="Sales", xlabel="Category")
plt.show()

# -------------------- Top 10 Products --------------------
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products by Sales:\n", top_products)

top_products.plot(kind="barh", title="Top 10 Products by Sales", xlabel="Sales")
plt.show()

# -------------------- Monthly Sales Trend --------------------
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales Trend:\n", monthly_sales)

monthly_sales.plot(marker="o", title="Monthly Sales Trend", ylabel="Sales", xlabel="Month")
plt.show()
