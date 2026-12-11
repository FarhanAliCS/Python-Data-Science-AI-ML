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
print("---------- : Student DataFrame : -----------")
print(df)
print("="*40)

# Student sorted by marks in ascending order
print("\n--------: Student sorted by Marks in Ascending order :---------")
print(df.sort_values(by="Marks"))

# student by marks in descending order
print("\n--------: Student sorted by Marks in Descending order :---------")
print(df.sort_values(by="Marks",ascending=False))

print("-------: Top 3 Students by Marks :--------")
df=df.sort_values(by="Marks",ascending=False)
print(df.head(3))

