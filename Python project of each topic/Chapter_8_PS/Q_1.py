# Write a program to find the greatest number among 3 using function
def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    else:
        return c

x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
z=int(input("Enter third number:"))

result=greatest(x,y,z)
print(f"The greatest number is: {result}")