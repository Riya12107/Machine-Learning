import pandas as pd 

students = pd.DataFrame({
    "ID" :[1,2,3],
    "Name":["riya","nirali","hasti"]
})

marks = pd.DataFrame({
    "ID" :[1,2,3],
    "Marks":[90,98,79]
})

result = pd.merge(students,marks,on="ID")
print(result)


#innerjoin
students = pd.DataFrame({
    "ID" :[1,2,3],
    "Name":["riya","nirali","hasti"]
})

marks = pd.DataFrame({
    "ID" :[2,3,4],
    "Marks":[90,98,79]
})


innerjoin = pd.merge(students,marks,on="ID",how="inner")
print("\nonly common valuees are kept")
print(innerjoin)

#left join

students = pd.DataFrame({
    "ID" :[1,2,3],
    "Name":["riya","nirali","hasti"]
})

marks = pd.DataFrame({
    "ID" :[2,3,4],
    "Marks":[90,98,79]
})


left = pd.merge(students,marks,on="ID",how="left")
print("\nkeeps all rows from the left Dataframe")
print(left)

#right join 
innerjoin = pd.merge(students,marks,on="ID",how="inner")
print("\nonly common valuees are kept")
print(innerjoin)

#left join

students = pd.DataFrame({
    "ID" :[1,2,3],
    "Name":["riya","nirali","hasti"]
})

marks = pd.DataFrame({
    "ID" :[2,3,4],
    "Marks":[90,98,79]
})


right = pd.merge(students,marks,on="ID",how="right")
print("\nkeeps all rows from the right Dataframe")
print(right)

#outerjoin
students = pd.DataFrame({
    "ID" :[1,2,3],
    "Name":["riya","nirali","hasti"]
})

marks = pd.DataFrame({
    "ID" :[2,3,4],
    "Marks":[90,98,79]
})


outerjoin = pd.merge(students,marks,on="ID",how="outer")
print("\nkeeps all rows from both data ")
print(outerjoin)
