import pandas as pd

data = pd.read_excel("Amazon.xlsx")

data.drop_duplicates()

print(data.info())
