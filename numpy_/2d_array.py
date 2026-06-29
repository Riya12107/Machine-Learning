import numpy as np

row = int(input("enter rows : "))
cols = int(input("enter cols : "))

l = []

for i in range (row):
    rows = []

    for j in range (cols):
        x=int(input(f"enter elements [{i}][{j}]: "))

        rows.append(x)
    l.append(rows)
arr = np.array(l)
print(arr)
print(np.shape(arr))
print(np.ndim(arr))