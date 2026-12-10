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

# Remove unnecessary spaces,Convert all column names to lower case  ,Replace spaces with underscore
df.columns = (
    df.columns.str.strip().str.lower().str.replace(" ","_")
)

print("\n",df.columns)
