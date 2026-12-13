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

#  Inner Join
print("\n"+"="*40)
print("        Inner Join")
print("="*40)
innerjoin = pd.merge(
    students,
    marks,
    on="Student_ID",
    how="inner"
)
print(innerjoin)


# OuterJoin
print("\n"+"="*40)
print("        Outer Join")
print("="*40)
outerjoin = pd.merge(
    students,
    marks,
    on="Student_ID",
    how="outer"
)
print(outerjoin)


# Left Join
print("\n"+"="*40)
print("        Left Join")
print("="*40)
leftjoin = pd.merge(
    students,
    marks,
    on="Student_ID",
    how="left"
)
print(leftjoin)


# Right Join
print("\n"+"="*40)
print("        Rigth Join")
print("="*40)
rightjoin = pd.merge(
    students,
    marks,
    on="Student_ID",
    how="right"
)
print(rightjoin)
