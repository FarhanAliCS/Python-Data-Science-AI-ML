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

print("\n"+"="*30)
print("         Percentiles")
print("="*30)
print(df["Marks"].quantile(0.25))
print(df["Marks"].quantile(0.50))
print(df["Marks"].quantile(0.75))

print("\n"+"="*40)
print("      Complete Staistical Summary")
print("="*40)
print(df.describe())