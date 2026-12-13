import pandas as pd

students = pd.DataFrame({
    "Student_ID": [1, 2, 3, 4, 5],
    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"],
    "Department": ["CS", "SE", "CS", "IT", "SE"]
})

marks = pd.DataFrame({
    "Student_ID": [1, 2, 3, 5, 6],
    "Marks": [85, 90, 95, 88, 75]
})

print("\n"+"="*40)
print("        Students info")
print("="*40)
print(students)

print("\n"+"="*40)
print("        Students Marks")
print("="*40)
print(marks)

print("\n"+"="*40)
print("        Students Merge on Student ID")
print("="*40)
merge = pd.merge(students , marks , on="Student_ID")
print(merge)

# It perform Inner Join By default . It join only common Common values from both dataframes