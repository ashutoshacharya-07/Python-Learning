a = ["Apple", 4, 56, False, 4.67, "Ball"]

print(a)                           #print the list
print(a[1:3])                      #print elements from index 1 to 2
print(a[1:])                       #print elements from index 1 to end
print(a[:3])                       #print elements from start to index 2

#   list methods

a.append("Cat")                   #add element at the end of the list
print(a)
a.insert(2, "Dog")                     #add element at index 2
print(a)

# there are more list method available like remove(), pop(),etc..