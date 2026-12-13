# Reading csv file 

import pandas as pd

df = pd.read_csv("D:\CLG\Datasets\Data.csv")

print(df)
# Uses first coulumn as index
df = pd.read_csv("D:\CLG\Datasets\Data.csv", index_col=0)
print(df)
# Read only selected no of rows
df = pd.read_csv("D:\CLG\Datasets\Data.csv", nrows=3)
print(df)
# read on selected columns
df = pd.read_csv("D:\CLG\Datasets\Data.csv", usecols=["Country","Age"], index_col=0)
print(df)

# Reading Excel Files 

df = pd.read_excel("students.xlsx")

print(df)

# read a particular sheet

df = pd.read_excel("student.xlsx", sheet_name="Sheet1")
print(df)

# read multiple sheets

data = pd.read_excel("students.xlsx", sheet_name=None)
print(df)


# Read JSON file 

df = pd.read_json("student.json")
print(df)


# Read TXT files 

df = pd.read_csv("students.txt", sep=",")
print(df)

