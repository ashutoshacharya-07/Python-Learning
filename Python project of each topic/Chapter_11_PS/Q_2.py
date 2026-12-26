# Create a class Pets from class " Animal " and futher create a class Dog from pets.Add a method bark
# to class Dog

class Animals:
    @staticmethod
    def display():
        print("I am an animal. ")

class Pets(Animals):
    @staticmethod
    def display():
        print("I am pets.")

class Dog(Pets):
    @staticmethod
    def display():
        print("I am dog.")

    def bark(self):
        print("Dog barks! Woff Woff")

z= Dog()
z.display()
z.bark()