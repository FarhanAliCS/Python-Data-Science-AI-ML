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

print("\n"+"="*50)
print("Task 1:      Student Whose Marks > 80")
print("="*50)
print(df[df["Marks"] > 80])

print("\n"+"="*50)
print("Task 2:       Student Marks less then 60")
print("="*50)
print(df[df["Marks"] < 60])

print("\n"+"="*50)
print("Task 3:        Student Age is 20")
print("="*50)
print(df[df["Age"] == 20])

print("\n"+"="*50)
print("Task 4:        All Student Except IT Department ")
print("="*50)
print(df[~(df["Department"] == "IT")])
