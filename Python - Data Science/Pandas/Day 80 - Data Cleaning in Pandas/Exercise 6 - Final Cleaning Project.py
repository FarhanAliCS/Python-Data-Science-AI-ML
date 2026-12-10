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

# Clean  Column Names
df.columns = (df.columns.str.strip().str.lower().str.replace(" ","_")) 

# Clean Student Names
df["student_name"] = df["student_name"].str.strip().str.lower().str.title()

#Standardized Department
df["department"] = df["department"].replace({"Computer Science":"CS"}).str.upper()

# Convert Age and Marks into integers
df["age"]=df["age"].astype(int)
df["marks"] = df["marks"].astype(int)

# Remove duplicate records
df = df.drop_duplicates()

print("\n------ : Clean DataFrame : -------")
print(df)
print("Shape    :",df.shape)
print("----: DataType :--\n",df.dtypes)


