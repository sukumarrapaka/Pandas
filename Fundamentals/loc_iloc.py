import pandas as pd

data = {
    'Name': ['Sukumar', 'Rahul', 'Arun', 'Priya', 'Kiran'],
    'Age': [19, 20, 21, 19, 22],
    'Branch': ['CSE', 'ECE', 'CSE', 'IT', 'ECE'],
    'Marks': [95, 85, 90, 88, 78],
    'CGPA': [9.5, 8.5, 9.0, 8.8, 7.8]
}

df = pd.DataFrame(data)

print(df)
#Selecting a single column
print(df['Name'])
#Selecting multiple columns
print(df[['Name', 'Age', 'Marks']])


# Selecting multiple rows
print(df[0:3])

#loc based selection

# select a single row
print(df.loc[0])

# select multiple rows
print(df.loc[0:2])

# Selecting a particular row and column
print(df.loc[0, 'Marks'])

# Selecting multiple columns from a particular row
print(df.loc[0, ['Name','Marks']])

# Selecting multiple rows and columns
print(df.loc[0:2, ['Name','Marks']])


#iloc based selection

# select a single row 
print(df.iloc[0])

# select multiple rows
print(df.iloc[0:2])

# select a particular value
print(df.iloc[0, 3])

# Selecting the last row
print(df.iloc[-1])

