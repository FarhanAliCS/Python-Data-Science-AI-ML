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

print("Correlation between Study_hours and Marks   :",df["Study_Hours"].corr(df["Marks"]))

print("\n Covariance between Study_Hours and Marks :",df["Study_Hours"].cov(df["Marks"]))

print("Correlation matrix for Age, Marks and Study_Hours :\n",df[["Age","Marks","Study_Hours"]].corr())

