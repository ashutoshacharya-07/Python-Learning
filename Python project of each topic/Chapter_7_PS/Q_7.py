# Write a program to print multiplication table of a number using for loop in reversed order

n=int(input("Enter number:"))
for i in range(10,0,-1):
    print(n," x ",i," = ", n*i)