import numpy as np

state = np.array ([
    [100,6],
    [200,12],
    [300,18],
    [400,24],
])
price = np.array([650,1250,1850,2450])


weight_liter = 0.06
bias_liter = 0


weight_price = 6
bias_price = 50


distance = int(input("enter km : "))

preidict_liter = np.dot(distance,weight_liter) + bias_liter

preidict_price = np.dot(distance,weight_price) + bias_price

print("preidict liter:",preidict_liter)
print("predict price: ",preidict_price)