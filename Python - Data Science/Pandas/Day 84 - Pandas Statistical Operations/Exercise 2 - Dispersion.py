import pandas as pd

data = {
    "Name": [
        "Ali", "Ahmed", "Sara", "Usman",
        "Ayesha", "Ashraf", "Farhan", "Aziz"
    ],
    "Age": [20, 21, 19, 22, 20, 21, 23, 22],
    "Marks": [85, 90, 95, 56, 88, 78, 99, 90],
    "Study_Hours": [4, 5, 6, 2, 5, 3, 7, 5],
    "Department": [
        "CS", "SE", "CS", "IT",
        "CS", "IT", "CS", "SE"
    ]
}

df = pd.DataFrame(data)
print("\n"+"="*50)
print("          Student DataFrame")
print("="*50)
print(df)

variance = df["Marks"].var()
standard_deviation = df["Marks"].std()
marks_range = df["Marks"].max() - df["Marks"].min()
max_marks = df["Marks"].max()
min_marks = df["Marks"].min()

print("\n"+"="*40)
print("          Dispersion")
print("="*40)
print("Variance           :",variance)
print("Standard_deviation :",standard_deviation)
print("Range              :",marks_range)
print("Maximum Marks      :",max_marks)
print("Minimum Marks      :",min_marks)

