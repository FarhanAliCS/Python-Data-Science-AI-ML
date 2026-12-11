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

# Sort by department in ascending order
print("-------: Sort by department in ascending order :--------")
print(df.sort_values(by="Department"))

# Sort by marks in descending order
print("-------: Sort by marks in descending order :-------" )
print(df.sort_values(by="Marks",ascending=False))

# Sort by department in descending and by Marks in descending order
print("---------: Sort by department in descending and by Marks in descending order :---------") 
print(df.sort_values(by=["Marks","Department"],ascending=[True,False]))