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

mode_department = df["Department"].mode()[0]

update_column = df["Department"].fillna(mode_department)

print("--------- : Update Department Column : --------")
print(update_column)