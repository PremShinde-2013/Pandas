# preserve data integrity
# smooth trends
# avoid data loss

# interpolate()

#  2 D labled data in table format (like in exel sheet)

#   each column is a series

#  rows and column have lables (index) 

import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie","Prem"],
    "Age": [20, 30, 40,None],
    "Salary": [50000, 60000, None, 80000]
}
df = pd.DataFrame(data)
print(df)


# liner , polinomial , time
df.interpolate(method = "linear",axis=0, inplace=True)

# df["Salary"] = df["Salary"].interpolate(method="linear")

print(df)


"""
-->  timer series data
--->  numeric data with trends
---->  avoid droping rows
"""