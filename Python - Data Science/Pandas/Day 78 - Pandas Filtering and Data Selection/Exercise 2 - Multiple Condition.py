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
print("Task 1:      Student Marks > 80 And Age < 22")
print("="*50)
print(df[(df["Marks"] > 80) & (df["Age"] < 22)])

print("\n"+"="*50)
print("Task 2:      Student From CS or Marks > 90    ")
print("="*50)
print(df[(df["Marks"] > 90) | (df["Department"] == "CS")])

print("\n"+"="*50)
print("Task 3:        Students Marks >= 70 And Department == IT ")
print("="*50)
print(df[(df["Marks"] >= 70) & (df["Department"] == "IT")])