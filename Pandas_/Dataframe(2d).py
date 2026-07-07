import pandas as pd

student = {
    "Name" : ["riya","hasti","nirali"],
    "Age"  : [18 ,19,20],
    "marks" : [78,67,58]

}

df = pd.DataFrame(student)

print(df)