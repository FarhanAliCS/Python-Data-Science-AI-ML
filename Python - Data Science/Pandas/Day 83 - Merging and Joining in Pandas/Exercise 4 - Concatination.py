import pandas as pd

df1 = pd.DataFrame({
   "Name":["Farhan","Ali","Ahmed"],
   "Age" :[20,21,23],
   "Marks":[90,89,78]
})
df2 = pd.DataFrame({
   "Name":["Rayan","Jalal","Raza"],
   "Age" :[22,21,23],
   "Marks":[88,89,98]
})

# Vertical Concatination
print("------ : Vertical Concatination : ------")
vertical = pd.concat([df1,df2],axis=0)
print(vertical)
# Horizontal Concatination
print("\n------ : Horizontal Concatination : ------")
horizontal = pd.concat([df1,df2],axis=1)
print(horizontal)

# Vertical with ignore indexes Concatination
print("\n------ : Vertical Concatination with Ignore_Index : ------")
verticalA = pd.concat([df1,df2],ignore_index=True,axis=0,)
print(verticalA)
