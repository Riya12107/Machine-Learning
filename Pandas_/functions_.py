import pandas as pd

std = {
    "Name": ["riya","hasti","foram","megha","megha"],
    "age" :[18,19,17,None,21],
    "marks":[90,87,91,78,78]
}
df = pd.DataFrame(std)
print(df)

# functions
print("\nhead Shows the first 5 rows.")
print(df.head())

print("\ntail Shows the last 5 rows.")
print(df.tail())

print("\nReturns the number of rows and columns")
print(df.shape)

print("\nShows column names.")
print(df.columns)

print("\nDisplays information about the DataFrame.")
print(df.info())

print("\nShows statistics for numeric columns.")
print(df.describe())


#Selecting a Column
print("\nSelecting a Column")
print(df["Name"])

#Selecting Multiple Columns
print("\nSelecting Multiple Columns")
print(df[["age","marks"]])

#Select row by label.
print("\nSelect row by label.")
print(df.loc[1])

#Select row by index.
print("\nSelect row by index.")
print(df.iloc[1])

print("\nChecks for missing value")
print(df.isnull())

print("\nCounts missing values.")
print(df.isnull().sum())

print("\nReplace missing values.")
df["age"] = df["age"].fillna(21)
print(df)

print("\nRemove rows with missing values.")
print(df.dropna())

print("\nCheck duplicate rows.")
print(df.duplicated())

print("\nRemove duplicate rows.")
print(df.drop_duplicates())

print("\nSort by Marks.")
print(df.sort_values("marks"))
print(df.sort_values("marks", ascending=False))

print("\ngroupby")
print(df.groupby("Name")["marks"].mean())

print("\nAdding a New Column")
df["result"] = "pass"
print(df)

print("\nUpdating a Value")
df.loc[0, "marks"] = 100
print(df)

print("\nFiltering Rows:")
print(df[df["marks"] > 90])

print("\nMaximum")
print(df["marks"].max())

print("\nMinimum")
print(df["marks"].min())

print("\nSum")
print(df["marks"].sum())