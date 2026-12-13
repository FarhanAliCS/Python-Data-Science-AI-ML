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

print("\n"+"="*40)
print("      Student Dataset")
print("="*40)
print(df)

report = df.groupby("Department").agg(
{
    "Name":"count",
    "Age" : "mean",
    "Marks":["mean","max","min"]})

print(report)