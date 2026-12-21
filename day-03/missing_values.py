"""
Day 3 - Detecting and Handling Missing Values
Run: uv run python day-03/missing_values.py
"""

import pandas as pd

# None values represent missing data in this example.
df = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan"],
        "Age": [20, None, 19, 22, None],
        "Marks": [85, 90, None, 95, 88],
        "Department": ["CSE", "ECE", None, "IT", "ECE"],
    }
)

print("ORIGINAL DATA WITH MISSING VALUES")
print(df)

# isna() returns True where a value is missing.
print("\nMISSING VALUE MASK")
print(df.isna())

# sum() counts True values, giving missing-value counts per column.
print("\nMISSING VALUES PER COLUMN")
print(df.isna().sum())

# dropna() removes rows that contain at least one missing value.
# Use this only when dropping those rows makes sense for your task.
rows_removed = df.dropna()
print("\nROWS WITH NO MISSING VALUES")
print(rows_removed)

# fillna() replaces missing values.
# For numeric columns, the median is often more robust to outliers than the mean.
cleaned = df.copy()
cleaned["Age"] = cleaned["Age"].fillna(cleaned["Age"].median())
cleaned["Marks"] = cleaned["Marks"].fillna(cleaned["Marks"].mean())

# For a categorical column, use the most frequent value (mode).
# mode() returns a Series, so [0] selects its first most-common value.
most_common_department = cleaned["Department"].mode()[0]
cleaned["Department"] = cleaned["Department"].fillna(most_common_department)

print("\nDATA AFTER FILLING MISSING VALUES")
print(cleaned)

# Verify that no missing values remain.
print("\nMISSING VALUES AFTER CLEANING")
print(cleaned.isna().sum())

# Important: calculate replacement values from training data only when
# building ML pipelines. Computing them from the full dataset can cause
# data leakage from the test set into training.
