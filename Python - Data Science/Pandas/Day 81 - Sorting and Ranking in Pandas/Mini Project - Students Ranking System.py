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

# Sort DataFrame by marks in descending order
print("\n"+"="*40)
print("       Sort Student By Marks in Descending Order")
df=df.sort_values(by="Marks",ascending=False)
print(df)
print("="*40)

# Create a rank column
df["Rank"] = df["Marks"].rank(ascending=False,method="min").astype(int)

# Highest marks student
print("\n"+"="*40)
print("        Highest Scoring student")
highest = df.loc[df["Marks"].idxmax()]
print(highest)
print("="*40)

# Lowest marks student
print("\n"+"="*40)
print("       Lowest Scoring Student")
lowest=df.loc[df["Marks"].idxmin()]
print(lowest)
print("="*40)

# Top 3 Students
print("\n"+"="*40)
print("       Top 3 Students")
print(df.head(3))
print("="*40)

# Sort by department First and Marks Second
print("\n"+"="*40)
print("    Sort By Department and Marks")
print(df.sort_values(by=["Department","Marks"],ascending=[True,False]))
print("="*40)



