"""
Day 3 - Loading and Inspecting Data
Learn how to read a CSV file and understand its contents.
Run: uv run python day-03/data_inspection.py
"""

from pathlib import Path
import pandas as pd

# Build the path relative to this Python file, so the script works
# regardless of the directory from which you run it.
csv_path = Path(__file__).with_name("students.csv")

# Create a small sample CSV if it does not exist yet.
# This makes the exercise runnable immediately.
if not csv_path.exists():
    sample_data = pd.DataFrame(
        {
            "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan"],
            "Age": [20, 21, 19, 22, 20],
            "Marks": [85, 90, 78, 95, 88],
            "Department": ["CSE", "ECE", "CSE", "IT", "ECE"],
        }
    )
    sample_data.to_csv(csv_path, index=False)
    print(f"Created sample dataset: {csv_path}")

# read_csv loads a CSV file into a DataFrame.
df = pd.read_csv(csv_path)

# head() shows the first five rows by default.
print("\nFIRST FIVE ROWS")
print(df.head())

# tail() shows the last five rows by default.
print("\nLAST FIVE ROWS")
print(df.tail())

# shape gives the number of rows and columns.
print("\nSHAPE:", df.shape)

# columns lists the column labels.
print("\nCOLUMNS:", list(df.columns))

# info() displays column names, non-null counts, and data types.
# It prints its result directly, so we do not wrap it in print().
print("\nDATAFRAME INFO")
df.info()

# describe() summarizes numerical columns (count, mean, std, min, etc.).
print("\nNUMERICAL SUMMARY")
print(df.describe())

# include="all" also summarizes non-numeric columns.
print("\nSUMMARY OF ALL COLUMNS")
print(df.describe(include="all"))

# isna().sum() counts missing values in each column.
print("\nMISSING VALUES PER COLUMN")
print(df.isna().sum())

# nunique() counts distinct values in each column.
print("\nUNIQUE VALUE COUNTS")
print(df.nunique())
