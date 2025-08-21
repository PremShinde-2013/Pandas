import pandas as pd 

data = pd.read_excel("Amazon.xlsx")

print(data)
print(data.isnull())
print(data.isnull().sum())