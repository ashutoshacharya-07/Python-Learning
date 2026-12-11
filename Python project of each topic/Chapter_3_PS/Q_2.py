# Write a program to fill in a letter template which looks like below:
# Dear <|name|>,
# You are selected!
# <|date|>

letter_template = '''Dear <|name|>,
You are selected!
Date: <|date|>
'''
print(letter_template.replace("<|name|>", "Ashutosh").replace("<|date|>", "13th August 2026"))