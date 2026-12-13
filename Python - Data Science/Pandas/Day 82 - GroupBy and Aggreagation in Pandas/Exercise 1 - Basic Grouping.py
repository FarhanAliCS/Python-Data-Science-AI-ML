import pandas as pd

data = {
    "Name": [
        "Ali", "Ahmed", "Sara", "Usman",
        "Ayesha", "Ashraf", "Farhan", "Aziz"
    ],
    "Age": [20, 21, 19, 22, 20, 21, 23, 22],
    "Marks": [85, 90, 95, 56, 88, 78, 99, 90],
    "Department": [
        "CS", "SE", "CS", "IT",
        "CS", "IT", "CS", "SE"
    ]
}

df = pd.DataFrame(data)
# Student DataSet
print("\n"+"="*40)
print("      Student Dataset")
print(df)
print("="*40)


# Record GroupBy department
print("\n"+"="*40)
print("        Each Department Record")
print("="*40)
result = df.groupby("Department")
for department , group in result:
    print("\n",department)
    print(group)


# Average Marks of Each Department
print("\n"+"="*40)
print("       Average Marks of Each Department")
print("="*40)
print(df.groupby("Department")["Marks"].mean())


# Total Marks of Each Department
print("\n"+"="*40)
print("      Total Marks For Each Department")
print("="*40)
print(df.groupby("Department")["Marks"].sum())