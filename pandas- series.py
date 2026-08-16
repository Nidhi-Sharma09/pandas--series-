#A Series is basically a single column of data with an index.
import pandas as pd

'''
creating series:
'''
data = [10, 20, 30, 40, 50]
s = pd.Series(data)
print(s)
#output: 0    10
#        1    20
#        2    30
#        3    40
#        4    50
'''NOTE : it made column of the data nad added index to it'''

marks=[85,89,55,76,84]
p= pd.Series(
    marks,
    index=['python','sql','maths','computational thinking','excel']
    )
print(p) 


'''
access values using the index:
'''
# label-based indexing---
print(p['python'])
#output: 85

# position-based indexing---
print(p.iloc[0])
#output: 85

