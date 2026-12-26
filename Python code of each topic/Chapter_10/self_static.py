class Employee:
    name="Ram"
    id=77

    def displayInfo(self):
        print("Name = ", self.name)
        print("Id = ", self.id)
    @staticmethod
    def greet():
        print("Good Morning.")
E1= Employee()
E1.displayInfo()
E1.greet()