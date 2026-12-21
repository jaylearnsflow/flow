"""
Day 3 - Grouping and Aggregation
Learn to calculate statistics for each category.
Run: uv run python day-03/groupby_aggregation.py
"""

import pandas as pd

df = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fatima"],
        "Department": ["CSE", "ECE", "CSE", "IT", "ECE", "CSE"],
        "Marks": [85, 90, 78, 95, 88, 72],
        "Age": [20, 21, 19, 22, 20, 23],
    }
)

print("STUDENT DATA")
print(df)

# groupby("Department") splits rows into groups by department.
# mean() calculates the average marks for each department.
print("\nAVERAGE MARKS BY DEPARTMENT")
print(df.groupby("Department")["Marks"].mean())

# agg() lets us calculate several statistics in one operation.
print("\nMULTIPLE STATISTICS BY DEPARTMENT")
summary = df.groupby("Department")["Marks"].agg(
    ["count", "mean", "min", "max", "sum"]
)
print(summary)

# Group by more than one column when you need more detailed groups.
print("\nAVERAGE MARKS BY DEPARTMENT AND AGE")
print(df.groupby(["Department", "Age"])["Marks"].mean())

# Named aggregation gives the output columns clear, custom names.
named_summary = df.groupby("Department").agg(
    student_count=("Name", "count"),
    average_marks=("Marks", "mean"),
    highest_marks=("Marks", "max"),
)
print("\nNAMED AGGREGATION")
print(named_summary)

# reset_index() converts the group labels from the index into normal columns.
summary_as_columns = named_summary.reset_index()
print("\nSUMMARY WITH DEPARTMENT AS A COLUMN")
print(summary_as_columns)
