import pandas as pd

data = pd.read_excel("Amazon.xlsx")

# print(data)
print(data[(data["Volume"]> 6106800) & (data["Volume"]<=14700000)])