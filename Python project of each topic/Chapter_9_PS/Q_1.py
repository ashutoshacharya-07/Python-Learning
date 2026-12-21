# Write a program to read the  text from the file "poem.txt" and check whether it contains
#  twinkle word or not 

f=open("poem.txt","r")
lines= f.read()
print(lines)

if(" twinkle" in lines):
    print("Yes it contains the word twinkle")
else:
   print("No it doesnot contain the word twinkle")

f.close()