import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "Salary": [50000, 60000, 70000]
})


# inserting data 

df["Bonus"] = df["Salary"] * 0.10   # Add new column
print(df)

#  using insert()

#   df.insert(loc, "Column Name", Data)

df.insert(0,"hello", [1,2,3])
print(df)


# Modify Existing Column

# df["Salary"] = df["Salary"] + 5000


# # Rename Columns 

# df.rename(columns={"Salary": "Income"}, inplace=True)
# print(df)  

# # Reorder Columns
# df = df[["Name", "Income", "Age", "Bonus"]]
