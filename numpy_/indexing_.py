import numpy as np

arr = np.array([10,20,30,40,50])

n = int(input("Enter which  index's you want : "))


print(arr[n])

value = int(input("Enter the value: "))
if value in arr:
    print(arr.tolist().index(value))
else:
    print("Element is not found !!")


print("2 DIMENSIONAL array")
arr = np.array([
    [10,20,60],
    [30,40,50]
])

row = int(input("enter row index: "))
col = int(input("enter col index: "))

print("Elements: ",arr[row][col])

# value = int(input("enter value: "))
import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

value1 = int(input("Enter value1: "))

index = np.where(arr == value)

if len(index[0]) > 0:
    print("Row Index:", index[0][0])
    print("Column Index:", index[1][0])
else:
    print("Value not found!")

print(index)













