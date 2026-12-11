# Creating Series from list

import pandas as pd

data = [10, 34, 56, 32]
s = pd.Series(data)
print(s)

s = pd.Series(data, index=['a','b','c','d'])
print(s)

# Creatring Series From Dictionary

data = {'Java': 92, 'C++': 87, 'Python':94}
a = pd.Series(data)
print(a)

# Creating a Series from a NumPy Array

import numpy as np

arr = np.array([10, 20, 30, 40])
k = pd.Series(arr)
print(k)

# Creating a DataFrame from a List

data = [
    ['Sukumar',19,95],
    ['Sai',21,87],
    ['Kumar',20,92]
]

b = pd.DataFrame(data, columns=['Name', 'Age', 'Marks'])
print(b)

# Creating a DataFrame from a Dictionary

data = {
    'Name': ['Sukumar', 'Rahul', 'Arun'],
    'Age': [19, 20, 21],
    'Marks': [95, 85, 90]
}

df = pd.DataFrame(data)
print(df)

# Creating a DataFrame from a Numpy Array

arr = np.array([
    [19, 95],
    [20, 85],
    [21, 90]
])

df = pd.DataFrame(arr, columns=['Age','Marks'])
print(df)