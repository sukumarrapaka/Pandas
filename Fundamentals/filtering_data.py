import pandas as pd

data = {
    'Name': ['Sukumar', 'Rahul', 'Arun', 'Priya', 'Kiran',
             'Sai', 'Vijay', 'Ravi', 'Anil', 'Manoj'],

    'Age': [19, 20, 21, 19, 22, 20, 21, 22, 19, 20],

    'Branch': ['CSE', 'ECE', 'CSE', 'IT', 'ECE',
               'CSE', 'IT', 'ECE', 'CSE', 'IT'],

    'Marks': [95, 85, 90, 88, 78, 92, 65, 82, 96, 75],

    'CGPA': [9.5, 8.5, 9.0, 8.8, 7.8, 9.2, 6.5, 8.2, 9.6, 7.5],

    'Attendance': [95, 80, 85, 90, 70, 92, 60, 75, 98, 65]
}

df = pd.DataFrame(data)

print(df)

# filtering

print(df[df['Marks'] > 85])

print(df['Marks'] > 85)

# students who are not from CSE

print(df[df['Branch'] != 'CSE'])


# Operators

# AND &
print(df[(df['Marks'] > 85) & (df['CGPA']>8.5)])

# OR |
print(df[(df['Marks'] > 80) | (df['CGPA']>8.5)])

# NOT ~
print(df[~(df['Branch'] == 'CSE')])

# Filtering Using isin()

print(df[df['Branch'].isin(['CSE','ECE'])] )

print(df[df['Marks'].isin([85, 90, 95])])

# Filtering Using between()

print(df[df['Marks'].between(80, 90)])
# for excluding boundaries
print(df[df['Marks'].between(80, 90, inclusive='neither')])


#=================
# Filtering Missing Values

data = {
    'Name': ['A', 'B', 'C', 'D'],
    'Marks': [90, None, 85, None]
}

df = pd.DataFrame(data)

# to find rows containg missing marks
print(df[df['Marks'].isna()])

# to find rows without missing marks
print(df[df['Marks'].notna()])