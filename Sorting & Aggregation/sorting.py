# sorting data


"""
# sorting data 1 column  ---> sort(by="column name" , ascending=True/False, inplace= True)

True --> ascending
False --> decending


"""


import pandas as pd 

data = pd.read_excel("Amazon.xlsx")

# data.sort_values(by="Volume", ascending=False, inplace=True)   # ---> decending
# data.sort_values(by="Volume", ascending=True, inplace=True)  #  ---> ascending


print(data)
# for multi column

data.sort_values(by=["Close", "Volume"], ascending=[True,True], inplace=True)

print(data)