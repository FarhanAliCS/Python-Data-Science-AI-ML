# Sort dataframe by index in ascending order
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

# Create new column name Rank
df["Rank"] = df["Marks"].rank(method="min")

# Sort the dataframe by rank
df = df.sort_values(by="Rank")
print("------ : Updata DataFrame : ------")
print(df)








