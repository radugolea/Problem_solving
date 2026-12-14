#class creation
class Person:
    #created the init function
    def __init__(self,name,age):
        self.name=name
        self.age=age
        #created the display function
    def display(self):
        print("Name of the person is: ",self.name)
        print("Age of the person is: ",self.age)
# objects are created p1,p2
p1=Person("Radu",40)
p2=Person("Mary",50)
#printing the name and age of different objects based on the calss used
p1.display()
p2.display()