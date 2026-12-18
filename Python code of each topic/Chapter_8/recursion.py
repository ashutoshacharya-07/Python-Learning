def fact(n):
    if(n==1 or n==0):        # base condition
        return 1
    return n*fact(n-1)

x= int(input("Enter number:"))
print("Factorial is :", fact(x))