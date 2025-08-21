#  2 D labled data in table format (like in exel sheet)

#   each column is a series

#  rows and column have lables (index) 

import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "Salary": [50000, 60000, 70000]
}
df = pd.DataFrame(data)
print(df)

# df.to_csv("output.csv", index = True)  # --> to save in csv

# Save to Excel
df.to_excel("output.xlsx", index=False)
df.to_json("output.json", index=True)
print("Excel file created successfully!")
