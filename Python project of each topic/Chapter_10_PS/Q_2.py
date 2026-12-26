# Write a program having class Calculator capable of finding the square, cube, and square root of 
# a number and also add the static method to greet the user "Good Morning"
class Calculator:
    def __init__(self,num):
        self.num=num

    def square(self):
        print("The square of the given number is : ", self.num**2)
    def cube(self):
        print("The cube of the given number is : ", self.num**3)
    def squareroot(self):
        print("The square root of the given number is : ", self.num*0.5)
    @staticmethod
    def greet():
        print("Good Morning")

n1= Calculator(4)
n1.greet()
n1.square()
n1.cube()
n1.squareroot()