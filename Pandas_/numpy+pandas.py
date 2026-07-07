import numpy as np
import pandas as pd

employee = pd.read_csv("salary.csv")

df = pd.DataFrame(employee)

bouns = np.array([0.10,0.10,0.10,0.10])

df["bouns"] = df["salary"] * bouns

df["new_salary"] = df["salary"] + df["bouns"]

print(df)

