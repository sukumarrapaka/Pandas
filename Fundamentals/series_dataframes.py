# Series

import pandas as pd

marks = pd.Series([85, 92, 95, 78])
print(marks)

# Accessing Series elements

print(marks[0])
print(marks[1])

# Creating a Series with custom indexes

marks = pd.Series([85, 92, 95, 78], index=['Ravi','Sukumar','Uday','Sahit'])
print(marks)

# Access values using Labels 

print(marks['Sukumar'])

# DATA FRAMES

# Create a DataFrame

data = {
    "Name": ["Ravi","Kumar","Sai"],
    "Age": [19, 21, 20],
    "Marks": [92, 85, 97]
}

df = pd.DataFrame(data)
print(df)

# Accessing DataFrame Columns

print(df["Marks"])
print(df["Name"])

# Access a particular value

print(df["Marks"][2])
print(df["Name"][1])

