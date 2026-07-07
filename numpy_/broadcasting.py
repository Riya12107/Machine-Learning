import numpy as np 

a = np.array([10,11])

b = np.array([20,46])

c=np.array([
    [10,20],
    [30,40],
    [50,60]
])

d = np.array([
    [33,44,],
    [66,77],
    [89,90]
])

print("Sum of 1d array",a + b )
print("Multiplication of 1d array",a * b )
print("Divison of 1d array",a / b )

print("Sum of 2d array" )
print(c + d)
print("Multiplication of 2d array" )
print(c * d)
print("Divison of 2d array")
print(c / d )


print("1d * 2d")
print(a * c)