"""
Day 3 - Pandas Basics
Learn Series (one-dimensional) and DataFrames (two-dimensional).
Run: uv run python day-03/pandas_basics.py
"""

import pandas as pd

# A Series is like one labeled column of data.
# Here, the student names become the index labels.
marks = pd.Series(
    [85, 90, 78, 95, 88],
    index=["Alice", "Bob", "Charlie", "Diana", "Ethan"],
    name="Marks",
)

print("STUDENT MARKS (SERIES)")
print(marks)

# Series provides convenient calculations.
print("\nAverage:", marks.mean())
print("Highest:", marks.max())
print("Lowest:", marks.min())
print("Total:", marks.sum())

# idxmax() returns the index label associated with the largest value.
print("Top student:", marks.idxmax())

# A DataFrame is a table made of rows and columns.
students = {
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 78, 95, 88],
}
df = pd.DataFrame(students)

print("\nSTUDENT DATAFRAME")
print(df)

# Select one column. This returns a Series.
print("\nNames:")
print(df["Name"])

# iloc selects rows/columns by integer position; row 0 is the first row.
print("\nFirst student (by position):")
print(df.iloc[0])

# loc selects by index label. The default DataFrame index is 0, 1, 2, ...
print("\nStudent with index label 0:")
print(df.loc[0])

# Select a single value using row label and column label.
print("\nName in first row:", df.loc[0, "Name"])

# shape returns (number_of_rows, number_of_columns).
print("\nShape:", df.shape)
print("Columns:", list(df.columns))
print("Data types:\n", df.dtypes)

print("\nAverage marks:", df["Marks"].mean())
