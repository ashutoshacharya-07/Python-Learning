# Write a recursive function to calculate the sum of first n natural number 

def sum (n):
    if(n==1):
        return 1
    return n+ sum(n-1)

x= int(input("Enter a number to which you need to find the sum:"))
a= sum(x)

print(f"Sum of first {x} natural number is :",a)
