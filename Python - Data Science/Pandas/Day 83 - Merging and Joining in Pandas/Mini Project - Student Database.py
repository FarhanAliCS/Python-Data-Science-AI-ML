import pandas as pd

students = pd.DataFrame({
    "Student_ID":[1,2,3,4,5],
    "Name":["Ahmed","Raza","Aman","wadan","Ali"],
    "Department":["CS","IT","SE","CS","SE"]
})
marks = pd.DataFrame({
    "Student_ID":[1,2,3,4,5],
    "Marks":[90,89,78,99,88],
    "Grade":["A","B","C","A+","B"]
})
attendance= pd.DataFrame({
    "Student_ID":[1,2,3,4,5],
    "Attendance_Percentage":[89.0,68.2,88.4,95.0,55.2]
})
print("\n"+"="*66)
print("                      Final DataFrame")
print("="*66)
final_dataframe = pd.merge(students,marks,on="Student_ID").merge(attendance,on="Student_ID")
print(final_dataframe)
