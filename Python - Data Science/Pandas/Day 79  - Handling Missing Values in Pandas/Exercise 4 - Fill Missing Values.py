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

print("\n"+"="*40)
print(" Fill Missing Ages with 21")
print("="*40)
print(df["Age"].fillna(21))

print("\n"+"="*40)
print(" Fill Missing Marks with 0")
print("="*40)
print(df["Marks"].fillna(0))

print("\n"+"="*40)
print(" Fill Missing Department with Unknown")
print("="*40)
print(df["Department"].fillna("Unknown"))

