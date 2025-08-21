import pandas as pd

"""

df.drop(columns= [""], inplace= True)

"""

data = pd.read_excel("Amazon.xlsx")

print(data)
data.drop(columns=["Volume"], inplace=True)
data.drop(columns=["Volume","Close"], inplace=True)
print(data)

# print(data.info())
