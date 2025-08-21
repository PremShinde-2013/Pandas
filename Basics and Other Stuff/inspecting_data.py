# head and tail  --> return top and bottom 5 data
# head(n)  & tail()   -->  return n data rows


"""

1- cloumns, rows?
2- what type of?
3- missing data?
info()
method
1- number of rows and cloumns
2- column name
3- int64 float64 object
4- non null counts
5- memory usage of the data frame |

"""

import pandas as pd

data = pd.read_excel("Amazon.xlsx")

# print(data.head(6))

# print(data.shape)       # (rows, columns)

print(data.columns)

# print(data.info())      # Column info, nulls, data types

# print(data.describe())  # Summary stats for numeric columns (count, mean, min, max, std)
