
# The self parameter represents the class instnace itself,
# allowing us to access and modify the class attributes and methods.

class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def display(self):
        return self.brand, self.model

car=Car("Toyota", "Corolla")  
print(car.display())      


# Object Initialization & Method Invocation
class gfg:
    def __init__(self,topic):
        self._topic=topic

    def topic(self):
        print("Topic : ", self._topic)    

inst=gfg("Python")
inst.topic()


# Circle Class for Area Calculation
class Circle:
    def __init__(self,r):
        self.r=r

    def area(self):
        a=3.14 * self.r **2
        return a

cir=Circle(5)
print("Area of the circle is : ", cir.area())        

# self refers to the current instnace of the class