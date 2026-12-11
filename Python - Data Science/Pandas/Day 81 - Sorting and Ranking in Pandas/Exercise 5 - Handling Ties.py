# Sort dataframe by index in ascending order
import pandas as pd

tie_data = {
    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"],
    "Marks": [90, 90, 80, 70, 80]
}

tie_df = pd.DataFrame(tie_data)
print("---------- : Student DataFrame : -----------")
print(tie_df)
print("="*40)

tie_df["Average"] = tie_df["Marks"].rank(
    ascending=False, method="average"
)

tie_df["Min"] = tie_df["Marks"].rank(
    ascending=False, method="min"
)

tie_df["Max"] = tie_df["Marks"].rank(
    ascending=False, method="max"
)

tie_df["Dense"] = tie_df["Marks"].rank(
    ascending=False, method="dense"
)

print(tie_df)







