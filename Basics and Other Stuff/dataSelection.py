# head and tail  --> return top and bottom 5 data
# head(n)  & tail()   -->  return n data rows


import pandas as pd

data = pd.read_excel("Amazon.xlsx")

# print(data["Volume"])
# print(data[["Date", "Volume"]])  # Select multiple columns



# print(data.loc[0])            # Select row by label  --> row start with 0 return 1st row
# print(data.iloc[1])           # Select row by index  --> return 2nd row
