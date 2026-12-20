# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 5
# Question: 5.3 - Executive Business Analytics Dashboard

import matplotlib
matplotlib.use("Agg")  # works without a display; remove this line to show the window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

rng = np.random.default_rng(7)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([120, 135, 150, 142, 160, 175, 190, 185, 200, 215, 240, 260]) * 1000
expenses = np.array([90, 100, 105, 110, 115, 125, 130, 135, 140, 150, 160, 170]) * 1000
profit = revenue - expenses
ad_spend = np.array([8, 10, 12, 11, 14, 16, 18, 17, 20, 22, 28, 30]) * 1000
categories = ["Electronics", "Clothing", "Home", "Beauty", "Sports"]
cat_sales = [520, 410, 330, 270, 190]
order_values = rng.normal(loc=1500, scale=450, size=400).clip(100)

df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
                   "Profit": profit, "Ad_Spend": ad_spend})
df.to_csv("business_data.csv", index=False)
print(df)

k_fmt = FuncFormatter(lambda x, _: f"{x / 1000:.0f}K")

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Executive Business Analytics Dashboard - FY 2026", fontsize=18, fontweight="bold")

# (1) Line plot
ax = axes[0, 0]
ax.plot(months, revenue, marker="o", color="#1f77b4", linewidth=2, label="Revenue")
ax.plot(months, expenses, marker="s", color="#d62728", linewidth=2, linestyle="--", label="Expenses")
ax.fill_between(months, expenses, revenue, color="#1f77b4", alpha=0.1)
ax.set_title("Monthly Revenue vs Expenses")
ax.set_xlabel("Month")
ax.set_ylabel("Amount (Rs.)")
ax.yaxis.set_major_formatter(k_fmt)
ax.legend()

# (2) Scatter plot with trend line
ax = axes[0, 1]
sc = ax.scatter(ad_spend, profit, c=np.arange(12), cmap="viridis", s=90, edgecolor="k", label="Months")
m, b = np.polyfit(ad_spend, profit, 1)
xs = np.linspace(ad_spend.min(), ad_spend.max(), 50)
ax.plot(xs, m * xs + b, "r--", label=f"Trend (slope={m:.2f})")
ax.set_title("Ad Spend vs Profit")
ax.set_xlabel("Ad Spend (Rs.)")
ax.set_ylabel("Profit (Rs.)")
ax.xaxis.set_major_formatter(k_fmt)
ax.yaxis.set_major_formatter(k_fmt)
cb = fig.colorbar(sc, ax=ax)
cb.set_label("Month index (0 = Jan)")
ax.legend()

# (3) Bar chart
ax = axes[1, 0]
colors = ["#2ca02c", "#ff7f0e", "#9467bd", "#8c564b", "#17becf"]
bars = ax.bar(categories, cat_sales, color=colors, label="Sales (Rs. thousands)")
ax.bar_label(bars, padding=3)
ax.set_title("Category-wise Sales")
ax.set_xlabel("Product Category")
ax.set_ylabel("Sales (Rs. thousands)")
ax.legend()

# (4) Histogram
ax = axes[1, 1]
ax.hist(order_values, bins=20, color="#e377c2", edgecolor="white", label="Orders")
ax.axvline(order_values.mean(), color="black", linestyle="--", label=f"Mean = {order_values.mean():.0f}")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order Value (Rs.)")
ax.set_ylabel("Number of Orders")
ax.legend()

fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig("dashboard.png", dpi=200)
print("Saved: dashboard.png")
