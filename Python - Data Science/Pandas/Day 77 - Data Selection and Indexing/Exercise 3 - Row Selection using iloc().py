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

# Select The First Row
print("\n"+"="*40)
print("          First Row")
print("="*40)
print(df.iloc[0])

# Select the Last Row
print("\n"+"="*40)
print("          Last Row")
print("="*40)
print(df.iloc[-1])

# Select Sara Name Using Row and Column Position
print("\n"+"="*40)
print("          Specific Student Name")
print("="*40)
print(df.iloc[2,0])

# Select First Three Row
print("\n"+"="*40)
print("          First Three Rows")
print("="*40)
print(df.iloc[:3])

# Name and Marks column Using their position
print("\n"+"="*40)
print("          Name And Marks Column")
print("="*40)
print(df.iloc[:,[0,2]])