# Write a program to find the factorial of a given number

n=int(input("Enter a number:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
    i=i-1

print(fact)