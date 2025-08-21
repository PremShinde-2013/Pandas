# summary statistics

"""

data["column"].mean()
data["column"].max()
data["column"].min()
data["column"].sum()

"""


import pandas as pd 

data = pd.read_excel("Amazon.xlsx")

# 
minValue = data["Volume"].min()
print(minValue)
