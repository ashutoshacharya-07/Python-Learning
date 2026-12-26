# 5. Write a class Plane which has methods to book a ticket, get status (no. of seats)
#  and get fare information of Plane running under Nepal Airlines.


occupied_seat=["6A","7D","5E", "5F" ]
class Plane:
    print("Nepal Airlines:")
    def __init__(self,seat):
        self.seat=seat
        if(self.seat in occupied_seat):
            print("This seat is occupied. Look for other available seat.")
        else:
            print("The seat is available.")
            print("And your total cost is : Rs 5000")

x= input("Enter the seat you want :")
P1=Plane(x)