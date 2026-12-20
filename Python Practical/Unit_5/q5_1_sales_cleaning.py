# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1016],
    "Date": pd.date_range("2026-01-05", periods=16, freq="3D"),
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", np.nan, "East", "West", "North", "South", "East", "West"],
    "Category": ["Electronics", "Furniture", "Stationery", "Electronics", "Furniture",
                 "Stationery", "Electronics", "Furniture", "Stationery", "Electronics",
                 np.nan, "Stationery", "Electronics", "Furniture", "Stationery", "Electronics"],
    "Product": ["Laptop", "Chair", "Pen Box", "Phone", "Desk", "Notebook", "Tablet", "Shelf",
                "Marker", "Monitor", "Sofa", "Stapler", "Camera", "Table", "Folder", "Speaker"],
    "Units_Sold": [5, 12, 100, 8, 4, 150, np.nan, 7, 90, 6, 3, 60, 4, 9, 80, 11],
    "Unit_Price": [55000, 3500, 120, 25000, 12000, 60, 30000, 4500, 45, np.nan, 25000, 150, 40000, 9000, 35, 3000],
}
df = pd.DataFrame(data)
# add 2 intentional duplicate rows
df = pd.concat([df, df.iloc[[2]], df.iloc[[5]]], ignore_index=True)

print("RAW DATA:", df.shape)
print(df)
print("\nMissing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

# ---- cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
print("\nAfter removing duplicates:", df.shape)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("Missing after imputation:", int(df.isna().sum().sum()))

# ---- Series arithmetic with index alignment ----
df = df.set_index("Order_ID")
total = df["Units_Sold"] * df["Unit_Price"]       # aligned on Order_ID
df["Total_Sales"] = total
discount = pd.Series({1001: 0.10, 1004: 0.05, 1013: 0.08})  # partial series -> alignment gives NaN
df["Discount_Pct"] = discount
df["Net_Sales"] = (df["Total_Sales"] * (1 - df["Discount_Pct"].fillna(0))).round(2)
print("\nCLEANED DATA:\n", df)

# ---- loc / iloc ----
print("\nloc  -> orders 1001-1005, selected cols:\n", df.loc[1001:1005, ["Region", "Product", "Total_Sales"]])
print("\niloc -> first 3 rows, cols 2-5:\n", df.iloc[:3, 2:6])
print("\nloc filter -> Electronics with Total_Sales > 100000:\n",
      df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] > 100000), ["Product", "Region", "Total_Sales"]])

# ---- groupby + agg ----
print("\nSummary by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nSummary by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nRegion x Category (sum):\n", df.pivot_table(index="Region", columns="Category",
                                                      values="Total_Sales", aggfunc="sum", fill_value=0))
print("\ndescribe():\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("sales_cleaned.csv")
print("\nSaved: sales_cleaned.csv")
