"""
Day 3 - Selecting, Filtering, and Sorting Data
Run: uv run python day-03/data_filtering.py
"""

import pandas as pd

# Create a DataFrame so this example does not depend on an external file.
df = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fatima"],
        "Age": [20, 21, 19, 22, 20, 23],
        "Marks": [85, 90, 78, 95, 88, 72],
        "Department": ["CSE", "ECE", "CSE", "IT", "ECE", "CSE"],
    }
)

print("ORIGINAL DATA")
print(df)

# Select one column: the result is a Series.
print("\nONLY THE NAME COLUMN")
print(df["Name"])

# Select multiple columns: pass a list of column names.
print("\nNAME AND MARKS COLUMNS")
print(df[["Name", "Marks"]])

# Filter rows using a Boolean condition.
high_scorers = df[df["Marks"] >= 85]
print("\nSTUDENTS WITH MARKS >= 85")
print(high_scorers)

# Combine conditions with & (AND). Put each condition in parentheses.
cse_high_scorers = df[
    (df["Department"] == "CSE") & (df["Marks"] >= 80)
]
print("\nCSE STUDENTS WITH MARKS >= 80")
print(cse_high_scorers)

# Use | (OR) when either condition may be true.
older_or_high_scorers = df[(df["Age"] >= 22) | (df["Marks"] >= 90)]
print("\nAGE >= 22 OR MARKS >= 90")
print(older_or_high_scorers)

# isin() checks whether values appear in a given collection.
selected_departments = df[df["Department"].isin(["CSE", "IT"])]
print("\nCSE OR IT STUDENTS")
print(selected_departments)

# loc selects by row/column labels; here we select rows and chosen columns.
print("\nSELECTED ROWS AND COLUMNS WITH LOC")
print(df.loc[df["Marks"] >= 85, ["Name", "Marks"]])

# Sort by marks from highest to lowest.
sorted_df = df.sort_values("Marks", ascending=False)
print("\nSORTED BY MARKS (DESCENDING)")
print(sorted_df)

# nlargest() is a convenient way to get the top N rows by a column.
print("\nTOP THREE STUDENTS")
print(df.nlargest(3, "Marks"))
