import pandas as pd

data = {
    'Name' : ['Sukumar', 'Rahul', 'Arun', 'Priya', 'Kiran'],
    'Age' : [19, 20, 21,19,22],
    'Branch' : ['CSE','ECE','CSE','IT','ECE'],
    'Marks' : [95,85,90,88,78],
    'CGPA' : [9.5, 8.5, 9.0, 8.8, 7.8]   
}

df = pd.DataFrame(data)

print(df)

# head()
c = df.head()
print(c) #print first five rows
c = df.head(2)
print(c) # print first two rows

# tail()

d = df.tail()
print(d)

d = df.tail(2)
print(d)

# Shape 
# no.of rows,columns

print(df.shape)

# Extract rows and columns separately

rows = df.shape[0]
columns = df.shape[1]

print("Rows:", rows)
print("Columns:", columns)

# columns

print(df.columns)

#Convert column names into a list
s = list(df.columns)
print(s)

#we can also change column names.
df.columns = ['Student_Name', 'Age', 'Department', 'Marks', 'CGPA']
print(df)

# info()

i = df.info()
print(i)

# describe()
d = df.describe()
print(d)


