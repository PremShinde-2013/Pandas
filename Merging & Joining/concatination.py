import pandas as pd

# Employee info
df1 = pd.DataFrame({
    "EmpID": [1, 2, 3, 4],
    "Name": ["Alice", "Bob", "Charlie", "David"]
})

# Salary info
df2 = pd.DataFrame({
    "EmpID": [1, 2, 4, 5],
    "Salary": [50000, 60000, 70000, 80000]
})

con = pd.concat([df1,df2])
coni = pd.concat([df1,df2], axis=1,ignore_index=True)

print(con)
print(coni)
