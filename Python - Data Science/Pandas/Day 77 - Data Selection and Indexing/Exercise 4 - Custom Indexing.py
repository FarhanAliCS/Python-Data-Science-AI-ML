import pandas as pd

data = {
    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 95, 70, 88],
    "Department": ["CS", "SE", "CS", "IT", "CS"]
}

df = pd.DataFrame(data)

print("\n"+"="*40)
print("          Students DataFrame")
print("="*40)
print(df)

# Set Custom indexes: s1,s2,s3,s4,s5
df.index =["s1","s2","s3","s4","s5"]

# Select Sara Complete Record Using loc
print("\n"+"="*40)
print("      Sara Complete Record Using loc")
print("="*40)
print(df.loc["s3"])

# Select Sara's Complete Record Using iloc
print("\n"+"="*40)
print("      Sara Complete Record Using iloc")
print("="*40)
print(df.iloc[2])

#Select Sara Marks Using loc
print("\n"+"="*40)
print("      Sara Marks Only")
print("="*40)
print(df.loc["s3","Marks"])


#Task 5
# Series mean one column or rows when we select one column only its series and when we select multiple column or row it become DataFrame

# Loc select on labels mean index and iloc select by position mean 1,2,3,...

# Because the loc the end the 2 is include so it become 3 and in iloc the the 2 is excluded from index

# Yes become iloc depend on position not labels
