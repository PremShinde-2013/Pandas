import pandas as pd

# Employee info
df1 = pd.DataFrame({
    "EmpID": [1, 2, 3, 4],
    "Name": ["Alice", "Bob", "Charlie", "David"]
})

# Salary info
df2 = pd.DataFrame({
    "Employee_ID": [1, 2, 4, 5],
    "Salary": [50000, 60000, 70000, 80000]
})

# Merge on EmpID
# merged = pd.merge(df1, df2, on="EmpID", how="inner")

#  on diffrent column names
merged = pd.merge(df1, df2, left_on="EmpID", right_on="Employee_ID", how="inner")

print(merged)
