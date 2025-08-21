# summary statistics

"""
--->   groupby("Column name 1")("Column name 2").sum()



"""


import pandas as pd 

data = pd.read_excel("Amazon.xlsx")

# grouped = data.groupby("Close")["Volume"].sum()


#  multi column grouping

grouped = data.groupby(["Open","Close"])["Volume"].sum()

"""
create group based on Close (common value) -->   
"""
print(grouped)
