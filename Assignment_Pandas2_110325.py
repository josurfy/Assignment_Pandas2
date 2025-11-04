# Compute the euclidean distance between series (points) p and q, without using a packaged formula.
# Input
import pandas as pd

p = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
q = pd.Series([10, 9, 8, 7, 6, 5, 4, 3, 2, 1])

q_1 = ((p-q)**2).sum()**0.5
print(q_1)

# Change the order of columns of a dataframe. Interchange columns 'a' and 'c'.
# Input
import numpy as np

df = pd.DataFrame(np.arange(20).reshape(-1, 5), columns=list('abcde'))
cols = list(df.columns.values)
q_2 = df[[cols[2]] + [cols[1]] + [cols[0]] + cols[3:4]]
print(q_2)

# Change the order of columns of a dataframe.  Create a generic function to interchange two columns, without hardcoding column names.
# Input
df = pd.DataFrame(np.arange(20).reshape(-1, 5), columns=list('abcde'))

cols = list(df.columns.values)
q_3 = df[[cols[2]] + [cols[1]] + [cols[0]] + cols[3:4]]
print(q_3)

# Format or suppress scientific notations in a pandas dataframe. Suppress scientific notations like ‘e-03’ in df and print upto 4 numbers after decimal.
# Input
# df = pd.DataFrame(np.random.random(4)**10, columns=['random'])
# df
# #>          random
# #> 0  3.474280e-03
# #> 1  3.951517e-05
# #> 2  7.469702e-02
# #> 3  5.541282e-28
# Desired Output
# #>    random
# #> 0  0.0035
# #> 1  0.0000
# #> 2  0.0747
# #> 3  0.0000

df = pd.DataFrame(np.random.random(4)**10, columns=['random'])
df['random'] = df['random'].apply(lambda x: '{:.4f}'.format(x))
q_4 = print(df)


# Create a new column that contains the row number of nearest column by euclidean distance. Create a new column such that, each row contains the row number of nearest row-record by euclidean distance.
# Input
# df = pd.DataFrame(np.random.randint(1,100, 40).reshape(10, -1), columns=list('pqrs'), index=list('abcdefghij'))
# df


df = pd.DataFrame(np.random.randint(1,100, 40).reshape(10, -1), columns=list('pqrs'), index=list('abcdefghij'))

i=0
j=0
lst = []
while i < len(df): 
    e = ((df.iloc[i,0:4] - df.iloc[j,0:4])**2).sum()**0.5
    lst.append(e)
    j += 1
    if j == 10:
        i += 1
        j = 0
df2 = pd.DataFrame(np.array(lst).reshape(10,10), columns=list('abcdefghij'), index=list('abcdefghij'))
df2.replace(0, np.nan, inplace=True)
df['nearest_row'] = df2.idxmin(axis=1)
df['dist'] = df2.iloc[0:10].min().round(1)
q_6 = print(df)

# Correlation is a statistical technique that shows how two variables are related. Pandas dataframe.corr() method is used for creating the correlation matrix. It is used to find the pairwise correlation of all columns in the dataframe. Any na values are automatically excluded. For any non-numeric data type columns in the dataframe it is ignored.

# Input
data = {'A': [45, 37, 0, 42, 50],
        'B': [38, 31, 1, 26, 90],
        'C': [10, 15, -10, 17, 100],
        'D': [60, 99, 15, 23, 56],
        'E': [76, 98, -0.03, 78, 90]
        }

df = pd.DataFrame(data)
q_7 = df.corr()
print(q_7)

