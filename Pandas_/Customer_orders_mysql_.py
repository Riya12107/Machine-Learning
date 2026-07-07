import mysql.connector
import pandas as pd 

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password= "rkapadiya",
    database = "main"
)
customers = pd.read_sql(" SELECT * FROM Customers",conn)
Orders = pd.read_sql(" SELECT * FROM Orders",conn)

print(customers)
print("\n",Orders)

inner = pd.merge(customers,Orders,on="CustomerID",how="inner")
print("\n","inner join")
print(inner)

left = pd.merge(customers,Orders,on="CustomerID",how="left")
print("\n","left join")
print(left)

Right = pd.merge(customers,Orders,on="CustomerID",how="right")
print("\n","Right join")
print(Right)

outer = pd.merge(customers,Orders,on="CustomerID",how="outer")
print("\n","outer join")
print(outer)

