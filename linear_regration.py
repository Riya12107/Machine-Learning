from sklearn.linear_model import LinearRegression
import numpy as np


stud=int(input("enter attedence: "))

attedence = np.array([[30], [40], [50], [60]])


marks = np.array([25,35,45,55])

model = LinearRegression()

model.fit(attedence,marks)

prediction = model.predict([[stud]])

with open ("students_marks.txt", "a") as f:
    f. write (f"Attendence: {stud} , Marks: {prediction[0]}\n")