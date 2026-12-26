# Example of multiple inheritancce

class Person:
    def __init__(self,name, age):
        self.name=name
        self.age=age

class Student:
    def __init__(self, mark):
        self.mark=mark

class Youtuber(Person, Student):
    def __init__(self, name, age,mark,follower):
        super().__init__(name, age)
        self.mark=mark
        self.follower= follower


    def display(self):
        print("Name: ", self.name)
        print("Age: ", self.age)
        print("Marks: ", self.mark)
        print("Follower: ", self.follower)

x= Youtuber("Ram", 19, 78,"300k")
x.display()