# Write a program to find the maximum number among the list using reduce

from functools import reduce
myList=[5,6,7,8,2,3,78,34,5633,56,903]

def greater(a,b):
    if(a>b):
        return a
    return b
print(reduce(greater,myList))