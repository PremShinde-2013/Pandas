import pandas as pd

data = pd.read_excel("Amazon.xlsx")

# print(data)
print(data["Volume"].mean())  
print(data.groupby("Close")["Volume"].mean())
