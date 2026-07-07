import numpy as np

state = np.array ([
    [100,10],
    [200,20],
    [300,30],
    [400,40],
])

weight =np.array ([
  0.9,
  0.19

])
bias = 5

print(state)
price = np.dot(state , weight + bias)
print(price)

km = int(input("enter kilometers: "))
liters=int(input("enter litter : "))

user = np.array([km ,liters])

x = np.dot(user , weight + bias)
print("your predicted price",x)

