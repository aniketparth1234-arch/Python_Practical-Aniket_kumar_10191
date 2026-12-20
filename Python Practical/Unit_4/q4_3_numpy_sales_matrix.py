# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

rng = np.random.default_rng(42)

# 1D array of 120 random daily sales -> (30 days, 4 stores)
flat = rng.integers(200, 1000, size=120).astype(float)
print("1D array shape:", flat.shape)
data = flat.reshape(30, 4)
print("Matrix shape  :", data.shape)

# inject a few invalid values (negative / NaN) to demonstrate cleaning
data[3, 1] = -50
data[10, 2] = np.nan
data[22, 0] = -999

weekly = data[:28].reshape(4, 7, 4)  # 4 full weeks (28 days) for a clean weekly view
print("Weekly view (4,7,4):", weekly.shape)
print("Alt view requested (3,10,4) on first 30 days:", data.reshape(3, 10, 4).shape)

# ---- replace invalid values with masked medians (per store) ----
invalid = np.isnan(data) | (data < 0)
print("\nInvalid cells found:", int(invalid.sum()))
masked = np.ma.masked_array(data, mask=invalid)
store_medians = np.ma.median(masked, axis=0).filled(0)
clean = np.where(invalid, store_medians, data)
print("Store medians used:", np.round(store_medians, 1))

# ---- statistics ----
print("\n--- Column-wise (per store) ---")
print("Sum   :", clean.sum(axis=0).round(1))
print("Mean  :", clean.mean(axis=0).round(2))
print("Std   :", clean.std(axis=0).round(2))
print("Argmax (best day index):", clean.argmax(axis=0))

print("\n--- Row-wise (per day) ---")
print("First 5 daily totals:", clean.sum(axis=1)[:5])
print("Best store per day (first 5):", clean.argmax(axis=1)[:5])

# ---- slicing ----
print("\nWeek 2, all stores (days 8-14):\n", clean[7:14])
print("Store 3 (index 2), first 7 days:", clean[:7, 2])
print("Last-week, store 1 & 4:\n", clean[-7:, [0, 3]])
weeks3 = clean.reshape(3, 10, 4)
print("Dekad view (3,10,4) -> mean per dekad per store:\n", weeks3.mean(axis=1).round(1))

# ---- boolean indexing: outliers above 90th percentile ----
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"\n90th percentile = {p90:.2f}; outliers count = {outliers.size}")
print("Outlier values:", np.sort(outliers)[::-1])
rows, cols = np.where(clean > p90)
print("First 5 outlier positions (day, store):", list(zip(rows[:5] + 1, cols[:5] + 1)))

# ---- broadcasting ----
share = clean / clean.sum(axis=1, keepdims=True) * 100  # % share per store each day
print("\nDay 1 percentage share per store:", share[0].round(2), "sum =", share[0].sum().round(2))
tax = np.array([1.05, 1.12, 1.18, 1.08])  # different tax multiplier per store
with_tax = clean * tax
print("Day 1 after store-wise tax:", with_tax[0].round(2))
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0)  # z-score
print("Z-score mean per store (~0):", normalized.mean(axis=0).round(6))
