from sklearn.linear_model import LinearRegression
import numpy as np 

#Attendence

x = np.array([[60],[70],[80],[85],[90],[95]])

#Marks

y = np.array([55,65,75,80,85,90])

model = LinearRegression()
model.fit(x,y)

print("weight: ",model.coef_[0])
print("bias: ",model.coef_[0])


attendence = int(input("ENter attendance: "))

prediction = model.predict([[attendence]])

print("prediction:",prediction[0])