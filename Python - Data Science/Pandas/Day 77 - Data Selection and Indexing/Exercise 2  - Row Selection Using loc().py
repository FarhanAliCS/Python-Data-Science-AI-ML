import pandas as pd

data = {
    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 95, 70, 88],
    "Department": ["CS", "SE", "CS", "IT", "CS"]
}

df = pd.DataFrame(data)

print("\n"+"="*40)
print("          Students DataFrame")
print("="*40)
print(df)


# Select the First Row
print("\n"+"="*40)
print("          First Row")
print("="*40)
print(df.loc[0])

# Select the third Student Complete Record
print("\n"+"="*40)
print("         Third Student")
print("="*40)
print(df.loc[2])

# Sara Marks
print("\n"+"="*40)
print("          Sara Marks")
print("="*40)
print(df.loc[2,"Marks"])

#First Three Rows
print("\n"+"="*40)
print("        First Three Rows")
print("="*40)
print(df.loc[:2])

#Name and Marks Column For First Three Students
print("\n"+"="*40)
print("    First Three Student Name and Marks")
print("="*40)
print(df.loc[:2,["Name","Marks"]])

