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

mean = df["Marks"].mean()
median = df["Marks"].median()
standard_diviation = df["Marks"].std()
highest_marks = df["Marks"].max()
lowest_marks = df["Marks"].min()
range = df["Marks"].max() - df["Marks"].min()
correlation = df["Study_Hours"].corr(df["Marks"])

print("\n"+"="*45)
print("            Statistical Report ")
print("="*45)
print("Average Marks                    :",mean)
print("Median Marks                     :",median)
print("Standard Diviation               :",standard_diviation)
print("Highest Marks                    :",highest_marks)
print("Lowest Marks                     :",lowest_marks)
print("Range                            :",range)
print("Correlation Study_Hour And Marks :",correlation)

