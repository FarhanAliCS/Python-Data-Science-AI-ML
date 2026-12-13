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

print("\n"+"="*40)
print("      Student Dataset")
print("="*40)
print(df)

avg_marks = df.groupby("Department")["Marks"].mean()

print("\n"+"="*40)
print("      Departmet with Highest Average Marks")
print("="*40)
print(avg_marks.idxmax(),"  ",avg_marks.max())


print("\n"+"="*40)
print("      Departmet with lowest Average Marks")
print("="*40)
print(avg_marks.idxmin(),"  ",avg_marks.min())

print("\n"+"="*40)
print("      Departmet with Highest Total Marks")
print("="*40)
total_marks = df.groupby("Department")["Marks"].sum()
print(total_marks.idxmax(),"  ",total_marks.max())

print("\n"+"="*40)
print("     Number of Students in Each Department")
print("="*40)
count= df.groupby("Department")["Marks"].count()
print(count)

