
# Abstract Base Class (abc) in Python
# An Abstract Base Class (ABC) is a class designed to define a common structure for other classes.
# It can contain abstract methods that subclasses must implement and regular methods that provide shared functionality.


# Creating Abstract Base Class
# Python provides the abc module to implemet abstract base classes.
# The ABC helper class and ABCMeta metaclass are commonly used for this purpose.
from abc import ABC,abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def describe(self):
        return f"Area: {self.area()}"

class Rectangle(Shape):

    def __init__(self, width,height):
        self.width=width
        self.height=height

    def area(self):
        return self.width * self.height

rect=Rectangle(4,5)
print(rect.area())           
print(rect.describe()) 