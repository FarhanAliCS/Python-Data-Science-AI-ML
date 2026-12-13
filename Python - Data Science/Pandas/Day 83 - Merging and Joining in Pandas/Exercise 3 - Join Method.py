import pandas as pd

students = pd.DataFrame(
    {
        "Name":["Farhan","Ahmed","Ali","Raza","Adnan","Ayan"],
        "Age" :[21,22,19,20,25,18]    },
        index=[1,3,5,7,9,11]
)
marks = pd.DataFrame({
    "Marks":[90,89,78,59,69,70]
},
index=[2,4,6,8,10,12])

print("\n"+"="*40)
print("      Student DataFrame")
print("="*40)
print(students)

print("\n"+"="*40)
print("      Marks DataFrame")
print("="*40)
print(marks)

# Inner Join
print("\n"+"="*40)
print("      Inner Join")
print("="*40)
inner_join = students.join(marks,how="inner")
print(inner_join)


# Outer Join
print("\n"+"="*40)
print("      Outer Join")
print("="*40)
outer_join = students.join(marks , how="outer")
print(outer_join)

# left Join
print("\n"+"="*40)
print("      Left Join")
print("="*40)
left_join = students.join(marks , how="left")
print(left_join)


# Right Join
print("\n"+"="*40)
print("      Right Join")
print("="*40)
right_join = students.join(marks , how="right")
print(right_join)