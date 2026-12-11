# write a program to detect double spaces in a string and replace them with single space.

name = "Ashutosh  is  a  good  boy"
print(name.find("  "))   # output contain the index of first occurrence of double space in the string
print("After replacing double spaces:")
print(name.replace("  "," "))