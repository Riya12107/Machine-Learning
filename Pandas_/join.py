import pandas as pd

df1 = pd.DataFrame({
    "Name": ["Rahul", "Priya"]
})

df2 = pd.DataFrame({
    "Marks": [85, 90]
})

result = df1.join(df2)

print(result)