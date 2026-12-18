# Write a python function to display multiplicatipon table of a given number

def mul(n):
    for i in range(1,11):
        print(n, " x ", i, " = ", n*i)

x=int(input("Enter number:"))
mul(x)