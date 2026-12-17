# Name: MUSKAN KUMARI | Roll No: RU-26-02344| Unit: 5 | Question: 5.1
import pandas as pd
import numpy as np

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 101, 102],
    "Date": pd.date_range("2026-01-01", periods=17, freq="D"),
    "Region": ["North", "South", "East", "West", "North", None, "East", "West", "South", "North", "East", "West", "South", "North", "East", "North", "South"],
    "Category": ["Electronics", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Electronics", "Clothing"],
    "Product": ["Phone", "Shirt", "Laptop", "Lamp", "Jeans", "Tablet", "Chair", "Jacket", "Mouse", "Table", "Shoes", "Monitor", "Sofa", "Cap", "Keyboard", "Phone", "Shirt"],
    "Units_Sold": [5, 10, 2, np.nan, 8, 4, 6, 7, 12, 3, np.nan, 5, 2, 15, 9, 5, 10],
    "Unit_Price": [20000, 1200, 55000, 1500, 2000, 25000, 3500, 3000, 800, 7000, 2500, 12000, 18000, 500, 1500, 20000, 1200]
}

df = pd.DataFrame(data)
print("Original Shape:", df.shape)

# 1. Remove duplicates & impute missing values
df = df.drop_duplicates(subset=["Order_ID"]).copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

# 2. Compute Total_Sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# 3. Filter using loc & iloc
high_sales = df.loc[df["Total_Sales"] > 20000, ["Order_ID", "Region", "Product", "Total_Sales"]]
print("\nHigh Sales (loc):\n", high_sales)
print("\nFirst 3 Rows (iloc):\n", df.iloc[:3, :5])

# 4. Groupby Aggregation & describe()
summary = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
print("\nGrouped Summary:\n", summary)
print("\nStatistical Summary:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())