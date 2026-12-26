class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def displayInfo(self):
        print("Name = ", self.name)
        print("Id = ", self.id)

E1 = Employee("Ram",88)
E1.displayInfo()