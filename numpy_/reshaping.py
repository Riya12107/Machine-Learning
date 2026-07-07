import numpy as np

l = []
dimension = input("Enter which dimension array [1D or 2D ]??: ")

if dimension == "1D":
    num = int(input("Enter how many elements you want: "))


    for i in range(num):
        data = int(input("Enter elements: "))

        l.append(data)

    arr = np.array(l)
    print(arr)

    reshape = input("You want to reshape your array[yes or no] ?? :")

    if reshape == "yes":
        row = int(input("Enter row index: "))
        col = int(input("Enter col index: "))

        print("Your reshaped array: ")
        print(arr.reshape(row,col))
    else:
        print("Your array: ",arr)

elif dimension == "2D":
    row = int(input("How many row : "))
    col = int(input("How many col: "))

    for i in range (row):
        rows = []

        for j in range (col):
            x=int(input(f"enter elements [{i}][{j}]: "))

            rows.append(x)
        l.append(rows)
    arr = np.array(l)
    print(arr)

    reshape = input("You want to reshape your array[yes or no] ?? :")

    if reshape == "yes":
        print(arr.reshape(row*col,))

    else:
        
        print(arr)

