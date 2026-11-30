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
print("Task 1:     Students with Marks greather then 85")
print("="*50)
print(df.query("Marks > 85"))

print("\n"+"="*50)
print("Task 2:     Students Department is CS")
print("="*50)
print(df.query("Department == 'CS'"))

print("\n"+"="*50)
print("Task 3:     Students whose Marks > 80 And Age > 19")
print("="*50)
print(df.query("Marks > 80 and Age > 19"))
