import pandas as pd 

customers = pd.read_csv("customers.csv")
order = pd.read_csv("c_orders.csv")

result = pd.merge(customers,order,on="CustomerID")
print(result)