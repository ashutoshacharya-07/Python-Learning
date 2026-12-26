# Create a class to represent a 2D vector and make another class to represent the 3D vector from that.

class Two:
    def __init__(self,x,y):
         self.x_axis= x
         self.y_axis=y
    # def display(self):
    #      print("The 2-D vector is: ")
    #      print(self.x,"i + ",self.y,"j")

class Three(Two):
     def __init__(self, x, y,z):
          super().__init__(x, y)
          self.z_axis= z
     def display(self):
             print("The 3-D vector is: ")
             print(self.x_axis,"i + ",self.y_axis,"j + ",self.z_axis,"k")     

a= Three(4,5,6)
a.display()