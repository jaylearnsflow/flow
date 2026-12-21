"""
Day 3 - Basic Data Preprocessing
Prepare a small dataset for a future machine-learning workflow.
Run: uv run python day-03/data_preprocessing.py

This is introductory preprocessing with Pandas, not a complete ML pipeline.
"""

import pandas as pd

df = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fatima"],
        "Age": [20, None, 19, 22, 20, 23],
        "Department": ["CSE", "ECE", "CSE", "IT", "ECE", "CSE"],
        "Study_Hours": [4.5, 3.0, None, 5.0, 4.0, 2.5],
        "Marks": [85, 90, 78, 95, 88, 72],
    }
)

print("RAW DATA")
print(df)

# Work on a copy so the original DataFrame remains unchanged.
data = df.copy()

# 1. Remove duplicate rows, if any.
data = data.drop_duplicates()

# 2. Fill missing numerical values with each column's median.
# Median is less affected by unusually high or low values than the mean.
for column in ["Age", "Study_Hours"]:
    data[column] = data[column].fillna(data[column].median())

# 3. Fill missing categorical values with the most frequent category.
data["Department"] = data["Department"].fillna(data["Department"].mode()[0])

# 4. Convert text categories into numeric indicator columns.
# Machine-learning algorithms generally need numerical input.
# drop_first=True avoids keeping a redundant reference category.
data_encoded = pd.get_dummies(
    data,
    columns=["Department"],
    drop_first=True,
    dtype=int,
)

# 5. Create a simple derived feature.
# This example groups study hours into a readable category.
data_encoded["High_Study_Hours"] = (
    data_encoded["Study_Hours"] >= 4.0
).astype(int)

# 6. Separate input features (X) from the target (y).
# In a supervised learning task, y is the value we want to predict.
# We exclude Name because it is an identifier, not a useful numeric feature here.
X = data_encoded.drop(columns=["Name", "Marks"])
y = data_encoded["Marks"]

print("\nPREPROCESSED DATA")
print(data_encoded)

print("\nFEATURES (X)")
print(X)

print("\nTARGET (y)")
print(y)

print("\nFEATURE DATA TYPES")
print(X.dtypes)

print("\nMISSING VALUES IN FEATURES")
print(X.isna().sum())

# Important ML note:
# In real projects, split into training and test sets first.
# Learn imputation values and encoding rules from training data only,
# then apply those learned transformations to the test data.
# This prevents data leakage and is usually handled with scikit-learn Pipelines.
