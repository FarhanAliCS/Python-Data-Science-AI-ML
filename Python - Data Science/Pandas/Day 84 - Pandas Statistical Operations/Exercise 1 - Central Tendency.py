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

print("\n            Central Tendency")
# Mean of Marks
print("="*40)
print("Mean :",df["Marks"].mean())

# median of Marks
print("\n"+"="*40)
print("Median :",df["Marks"].median())

# Mode of Marks
print("\n"+"="*40)
print("Mode :",df["Marks"].mode())

print("\n Mean of Age :",df["Age"].mean())
print("\n Mode of Age :\n",df["Age"].mode())


