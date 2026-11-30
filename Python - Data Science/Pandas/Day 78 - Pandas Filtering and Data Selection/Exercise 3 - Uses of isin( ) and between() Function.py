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
print("Task 1:      Student of CS and SE Department")
print("="*50)
print(df[df["Department"].isin(("CS","SE"))])

print("\n"+"="*50)
print("Task 2:      Students whose Marks is between 70 and 90")
print("="*50)
print(df[df["Marks"].between(70,90)])

print("\n"+"="*50)
print("Task 3:     Students whose Marks is between 60 and 85 ")
print("="*50)
print(df[df['Marks'].between(60,85 ,inclusive ="neither" )])
