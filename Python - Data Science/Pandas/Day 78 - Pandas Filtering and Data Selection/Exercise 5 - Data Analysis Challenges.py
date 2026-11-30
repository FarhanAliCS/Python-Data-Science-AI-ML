import pandas as pd

data = {
    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Ayesha" ,"Ashraf" , "Farhan" , "Aziz"],
    "Age": [20, 21, 19, 22, 20,21,23,22],
    "Marks": [85, 90, 95, 56, 88, 78 ,99,89],
    "Department": ["CS", "SE", "CS", "IT", "CS","IT","CS","IT"]
}

df=pd.DataFrame(data)


print("\n"+"="*50)
print("          Student DataFrame")
print("="*50)
print(df)

# Pass and Fail Students
pass_students = df["Marks"] >=60
fail_students = df["Marks"] < 60

print("\n"+"="*50)
print("Task 1:       All Pass Students ")
print("="*50)
print(df[pass_students])

print("\n"+"="*50)
print("Task 2:      All Fail Students")
print("="*50)
print(df[fail_students])

print("\n"+"="*50)
print("Task 3:    Passing Student Count  ")
print("="*50)

print(pass_students.sum())

print("\n"+"="*50)
print("Task 3:    Fail Student Count  ")
print("="*50)
print(fail_students.sum())

print("\n"+"="*50)
print("Task 3:    Passing Student Percentage  ")
print("="*50)
percentage = (pass_students.sum()/df.shape[0])*100
print(percentage)


