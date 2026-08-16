import pandas as pd

expenses=[1200, 500, 800, 1500, 300]
s=pd.Series(
    expenses,
    index=['Food', 'Travel', 'Shopping', 'Rent', 'Other']
)
print(s) 

print(s['Shopping'])
#or
print(s.iloc[2])

print(s.sum())

