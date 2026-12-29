myList= [1,2,3,4,5]
# example of map 
square= lambda x:x*x
sqList= map(square,myList)
print(list(sqList))

# example of filter

def even (n):
    if n%2==0:
        return True
    else:
        return False
print(list(filter(even,myList)))

# example of reduce
from functools import reduce
sum= lambda a,b: a+b
print(reduce(sum, myList))