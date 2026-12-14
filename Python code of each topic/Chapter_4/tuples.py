a= ()              #empty tuple
b= (1,)            #tuple with single element
c= (1, 2, "Apple", 4, 5,1)    #tuple with multiple elements
print(a)                           #print the tuple
print(b)                           #print the tuple with single element
print(c)                           #print the tuple with multiple elements
print(c[1:3])                      #print elements from index 1 to 2


# tuples methods

c.count(1)                   #count the number of occurrences of 1 in the tuple
print(c.count(1))              #print the count
c.index("Apple")              #find the index of "Apple" in the tuple
print(c.index("Apple"))        #print the index of "Apple"