# Write  a program to print the pattern:

# ***
# * *           for n=3
# ***

n=int(input("Enter nummer:"))
for i in range(n+1):
    if(i%2!=0):
        print("*"*n)

    elif(i%2==0):
        print("* "*(i))