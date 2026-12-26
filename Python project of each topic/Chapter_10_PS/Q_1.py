# Crate a program having class "Students" and store the info of the students

class Students:
    def __init__(self,name,roll,marks):
        self.name=name
        self.roll=roll
        self.marks=marks
    def displayInfo(self):
        print("Name:",self.name)
        print("roll:",self.roll)
        print("marks:",self.marks)

s1= Students("Ram", 7, 56.5)
print("Details of first Students:")
s1.displayInfo()

s2= Students("John", 9, 76.5)
print("Details of second Students:")
s2.displayInfo()