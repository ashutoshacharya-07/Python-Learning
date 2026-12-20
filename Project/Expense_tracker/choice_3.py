from data import expense
if(expense ):
    total= sum(expense.keys())
    print("Your total expense is Rs. ", total)
else:
    print("First you have to add the expense using choice 1.")