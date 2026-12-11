# Write a python program to print the content of the directory using the os module.

import os
directory_path = '/'
contents = os.listdir(directory_path)
print(contents)