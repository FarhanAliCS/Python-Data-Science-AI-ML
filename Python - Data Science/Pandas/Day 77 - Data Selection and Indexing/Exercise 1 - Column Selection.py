import pandas as pd

data = {
    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 95, 70, 88],
    "Department": ["CS", "SE", "CS", "IT", "CS"]
}

df = pd.DataFrame(data)
print("\n"+"="*40)
print("          Students DataFrame")
print("="*40)
print(df)


# Select only the Name Column
print("\n"+"="*40)
print("          Name Column Only")
print("="*40)
print(df["Name"])

# Select only the Marks Column
print("\n"+"="*40)
print("          Marks Column Only")
print("="*40)
print(df["Marks"])

# Select name and department together
print("\n"+"="*40)
print("        Name And Department Column")
print("="*40)
print(df[["Name","Department"]])

# Select Name , Age and Marks Togather
print("\n"+"="*40)
print("      Name ,Age And Marks Column")
print("="*40)
print(df[["Name","Age","Marks"]])