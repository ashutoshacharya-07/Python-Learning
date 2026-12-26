# Example of single inheritance

class Person:
    def __init__(self,name, age):
        self.name=name
        self.age=age

class Student(Person):
    def __init__(self, name, age, mark):
        super().__init__(name, age)
        self.mark=mark

    def display(self):
        print("Name: ", self.name)
        print("Age: ", self.age)
        print("Marks: ", self.mark)

x= Student("Ram", 19, 78)
x.display()