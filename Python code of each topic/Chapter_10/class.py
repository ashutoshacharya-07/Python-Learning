class Student:
    name="Ram"     #class attributes
    roll=7

s1= Student()
s1.marks=45         #object attributes(it will not make changes in the class)
print(s1.name, s1.roll,s1.marks)