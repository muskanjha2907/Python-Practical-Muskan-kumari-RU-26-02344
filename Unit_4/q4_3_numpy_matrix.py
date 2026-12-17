# Name: MUSKAN KUMARI | Roll No: RU-26-02344 | Unit: 4 | Question: 4.3
import numpy as np

np.random.seed(42)
raw_data = np.random.randint(10, 100, size=120).astype(float)

# Reshape into (30, 4) daily matrix and (3, 10, 4) 10-day/period view
matrix = raw_data.reshape(30, 4)
period_view = raw_data.reshape(3, 10, 4)

print("Matrix Shape:", matrix.shape, "| Period View Shape:", period_view.shape)
print("Store-wise Total (Col Sum):", matrix.sum(axis=0))
print("Store-wise Mean:", np.round(matrix.mean(axis=0), 2))
print("Store-wise Std Dev:", np.round(matrix.std(axis=0), 2))
print("Peak Day Index per Store (argmax):", matrix.argmax(axis=0))

# Slice: First 7 days of Store 1 & Store 2
print("\nWeek 1 (Stores 0 & 1):\n", matrix[:7, :2])

# Outliers above 90th percentile
p90 = np.percentile(matrix, 90)
outliers = matrix[matrix > p90]
print(f"\n90th Percentile: {p90:.2f} | Outliers Count: {len(outliers)}")

# Broadcasting: Percentage share of each store per day
row_totals = matrix.sum(axis=1, keepdims=True)
pct_share = (matrix / row_totals) * 100
print("\nDay 1 Percentage Share per Store:", np.round(pct_share[0], 2))

# Replace invalid values (< 0) with masked median
matrix[0, 0] = -5  # Intentional invalid value
valid_median = np.median(matrix[matrix >= 0])
matrix[matrix < 0] = valid_median
print(f"Replaced invalid value with median: {valid_median}")