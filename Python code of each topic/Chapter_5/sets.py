s=set()      # empty set
e= {1,45,36,"name", "marks"}
print(type(s))
print(e)

# methods in sets

print(len(e))             #return the length of the set
e.remove("name")           #remove the name from the set
print(e)
x=e.pop()                   #remove a random element from the given set
print(e)                 #print the set after removing a random element
print(x)               # print the removed element 


setA= {1,2,3,4}
setB= {4,5,6,7}
y=setA.union(setB)             #assign the union of the given two set to the variable y
print(y)
z= setA.intersection(setB)      #assign the intersection of the given two set to the variable z
print(z)