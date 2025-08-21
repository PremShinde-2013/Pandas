# dropna

#   data.dropna(axis=1 , inplace= true)   --->

#  axis = 1 -- removes column with missing value
#  axis = 0 -- removes row with missing value


"""

data.fillna(value, inplace= True)

"""

import pandas as pd 

data = pd.read_excel("Amazon.xlsx")

print(data)

# data.dropna(inplace=True)                     # dropna
# print(data)

data.fillna("Prem", inplace=True)
print(data)