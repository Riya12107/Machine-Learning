import pandas as pd

df1 = pd.DataFrame({
    "Name" : ["riya","priya"],
    "marks":[90,95]
})

df2= pd.DataFrame({
    "Name":["hasti","nirali"],
    "marks":[98,67]
})

result = pd.concat([df1,df2], ignore_index=True)
print(result)