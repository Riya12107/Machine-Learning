import numpy as np

n = int(input("enter how many elements you want to print:  "))

l = []

for i in range(n):
    x = float(input("enter element : "))

    l.append(x)

arr = np.array(l)

print(arr)

print("Linspace: ", np.linspace(0,10,5))

print("Arrange: ", np.arange(0,10,2))

print("Mean: ", np.mean(arr))

print("Maximum: ", np.max(arr))

print("Minimum: ", np.min(arr))

print("Sum: ", np.sum(arr))

print("Standardization: ", np.std(arr))

# print("Reshape: ", arr.reshape(2,3))

print("Transpose", arr.T)

print("Minimum: ", np.min(arr))

print("Random Int: ", np.random.randint(1,10,2))

print("Random float: ", np.random.rand(5))

print("datatype: ",arr.dtype)



