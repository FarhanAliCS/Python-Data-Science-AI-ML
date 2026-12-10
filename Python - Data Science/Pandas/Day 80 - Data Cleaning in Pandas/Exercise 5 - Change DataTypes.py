import pandas as pd

data = {
    " Student Name ": [
        " Ali ", "Ahmed", "Sara", " Ali ",
        "USMAN", "Fatima", "Ahmed"
    ],
    "Age ": [
        "20", "21", "19", "20",
        "22", "20", "21"
    ],
    "Marks ": [
        "85", "90", "95", "85",
        "70", "92", "90"
    ],
    "Department ": [
        "cs", "SE", "Computer Science",
        "cs", "it", "CS", "SE"
    ]
}

df = pd.DataFrame(data)

print("------: DataFrame :-------")
print(df)

# Standardized Column
df.columns = (df.columns.str.strip().str.replace(" ","_"))
# Change datatype of Age and Marks into  int
df["Marks"] = df["Marks"].astype(int) 
df["Age"] = df["Age"].astype(int)

# Result of converting datatype of Marks and Age into int from str
print(df[["Age","Marks"]])

