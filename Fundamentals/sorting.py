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
#====================
# sort_values()
#====================
# sorts a DataFrame based on values present in a particular column 

print(df.sort_values(by="Marks"))  # it does not automatically change the original DataFrame


# if we want to update the original DataFrame
df.sort_values(by='Marks', inplace=True)
print(df)

print(df.sort_values(by='Marks', ascending=False)) # For Descending Order


df.sort_values(by='Marks', ascending=False, inplace=True)
print(df)

# Sorting Using Mutliple Columns

print(df.sort_values(by=['Branch', 'Marks'],ascending=[True, False]))

print(df.sort_values(by=['Age', 'CGPA'], ascending=[True, False]))


#====================
# sort_index()
#====================

print(df.sort_index())
# this arranges rows according to their index labels in ascending order

# Descending index Order
print(df.sort_index(ascending=False))

# Sorting Columns
print(df.sort_index(axis=1))


# sorting with NaN values

print(df.sort_values(by='Marks', na_position='last')) # missing values appear at the bottom


print(df.sort_values(by='Marks', na_position='first')) # missing values appear at bottom

