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

print("\n"+"="*40)
print("      Students Group By Department And Age ")
print("="*40)
result = df.groupby(["Department","Age"])["Marks"].mean()
print(result)



print("\n"+"="*40)
print("      GroupBy Department and Age use(as_index = False) cal mean")
print("="*40)
result = df.groupby(["Department","Age"],as_index=False)["Marks"].mean()
print(result)
