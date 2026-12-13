import pandas as pd

data = {
    "Name": [
        "Ali", "Ahmed", "Sara", "Usman",
        "Ayesha", "Ashraf", "Farhan", "Aziz"
    ],
    "Age": [20, 21, 19, 22, 20, 21, 23, 22],
    "Marks": [85, 90, 95, 56, 88, 78, 99, 90],
    "Department": [
        "CS", "SE", "CS", "IT",
        "CS", "IT", "CS", "SE"
    ]
}

df = pd.DataFrame(data)
# Student DataSet
print("\n"+"="*40)
print("      Student Dataset")
print(df)
print("="*40)


# Using Aggreagate and groupby Function finding min , max , total , and average marks of each department
print("\n"+"="*40)
print("      Department-wise Marks Statistics")
print("="*40)
print(df.groupby("Department")["Marks"].agg(["mean","max","min","sum","count"]))