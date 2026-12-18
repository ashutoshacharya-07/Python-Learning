# Write a python function to print the follwing pattern 
# ***
# **
# *

def pattern(n):
    if(n==0):
        return
    print("*"*n)
    pattern(n-1)

z= int(input("Enter value of n:"))
pattern(z)