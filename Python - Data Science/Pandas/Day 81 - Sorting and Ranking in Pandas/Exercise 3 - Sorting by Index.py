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

df = pd.DataFrame(data,index=[8,3,6,1,7,2,5,4])
print("---------- : Student DataFrame : -----------")
print(df)
print("="*40)

# Sort dataframe by index in ascending order
print("\n-----: Sort dataframe by index in ascending order :------")
print(df.sort_index())

# Sort dataframe by index in descending order
print("\n-----: Sort dataframe by index in descending order :------")
print(df.sort_index(ascending=False))

