import numpy as np

l=[]

num = int(input("how many data you want to enter : "))

for i in range (num):
    x = int(input("enter data : "))
    l.append(x)

y=np.array(l)
print(y)
print(y + 10)
print(y - 10)
print(y * 10)
print(y / 10)

print(type(y))