# Write a program to find sum of first n natural number using while loop

n= int(input("Enter how many number:"))
sum=0
i=1;
while(i<=n):
    sum+=i
    i=i+1

print(sum)