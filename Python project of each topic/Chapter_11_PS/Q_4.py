# Create a class Complex to represent complex number along with the overload operator "+ ", and " *"
#  to add and multiply the given complex number

class Complex:
    def __init__(self,r,i):
        self.real= r
        self.imag= i

    def __add__(self, other):
        print("After addition of two complex number:")
        print(self.real+other.real," + ", self.imag+other.imag,"i")

    def display(self):
        print(self.real, " + ", self.imag, "i ")

x=Complex(4,5)
print("First Complex number : ")
x.display()
y=Complex(7,8)
print("Second Complex Number: ")
y.display()
x+y