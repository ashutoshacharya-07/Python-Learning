# Write a program to perform the division of two numbers and handle the exception when divided by zero.

a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
try:
    print("after dividing ",a," and ",b," = ",a/b)
except Exception as e:
    print(e)