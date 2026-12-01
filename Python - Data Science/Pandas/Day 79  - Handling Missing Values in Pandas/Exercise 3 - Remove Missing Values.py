import pandas as pd
import numpy as np

data = {
    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Ayesha", "Bilal", "Hamza", "Fatima"],
    "Age": [20, np.nan, 19, 22, np.nan, 23, 21, 20],
    "Marks": [85, 90, np.nan, 70, 88, np.nan, 78, 92],
    "Department": ["CS", "SE", "CS", np.nan, "CS", "IT", np.nan, "CS"]
}

df = pd.DataFrame(data)

print("\n"+"="*40)
print("         Student Dataframe")
print("="*40)
print(df)

# Remove rows with missing values
print("\n-------- : Remove rows with missing values : --------\n")
print(df.dropna())

# Remove column with missing values
print("\n-------- : Remove column with missing values : --------\n")
print(df.dropna(axis=1))

# Remove rows only when every value is missing

print("\n-------- : Remove rows only when every value is missing : ---------\n")
print(df.dropna(how="all"))

# Remove rows where age is missing
print("\n--------- : Remove rows where age is missing : ---------")
print(df.dropna(subset=["Age"]))
print(df)

