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
print("--------: DataFrame :---------")
print(df)

# Indentify Duplicate Rows
duplicated_row = df.duplicated()

#Count duplicate rows
count_duplicated_row = duplicated_row.sum()
print("\nTotal Duplicate Rows :",count_duplicated_row)

# Drop duplicate record
df = df.drop_duplicates(keep="first")
print("\n---------: Clean DataFrame From Duplicates:----------")
print(df)