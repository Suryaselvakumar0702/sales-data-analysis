import pandas as pd

# Load data
df = pd.read_csv("sales_data.csv")

# Explore data
print(df.head())
print(df.shape)
print(df.dtypes)

# Clean data
df['Quantity'].fillna(0, inplace=True)
df.drop_duplicates(inplace=True)

# Analysis
total_revenue = df['Total_Sales'].sum()
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()
avg_order_value = df['Total_Sales'].mean()

# Report
print("\n📊 SALES ANALYSIS REPORT")
print("-" * 30)
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Best Selling Product: {best_product}")
print(f"Average Order Value: ₹{avg_order_value:,.2f}")
