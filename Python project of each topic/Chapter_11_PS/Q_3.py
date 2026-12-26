# Create a class Employee and add salary and increment the properties to it 

class Employee:
    def __init__(self, name, id):
        self.name= name
        self.id = id

class Salary(Employee):
    def __init__(self, name, id, salary,percentage):
        super().__init__(name, id)
        self.salary= salary
        self.percentage= percentage
    def display(self):
        print("Name=",self.name)
        print("ID: ",self.id)
        print("Salary= ", self.salary)
        print("After increment: ")
        self.salary += self.salary*self.percentage/100
        print("The new salary: ", self.salary)

x= Salary("Ram", 77, 8800,40)
x.display()