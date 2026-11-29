# Constructors are special methods used to initialize obects when they are created from a class.
# When an object is created : 
# The __new__() method creates and returns a new instance of the class
# The __init__()method initialiazes the newly created object.

# __new__() Method
# This method is responsible for creating a new instance of a class.
# It allocares memory and return the new object.
# It is called before __init__.
# It is raraely needed in everyday programming,
# but it is useful when creating immutable objects, implementing singleton patterns,
# or controlling which instance gets created.

# _init__() Method
# initializes the newly created instance and is commonly used as a constructor in Python.
# It is called immediately after the object is created byy the __new__ method and is responsible for initializing attributes of the instance.
# It does not return anything (return None by default).

# Types of constructors

# 1. Default Constructor
# does not take any parameters other than self.
# initializes the object with default attribute values.
class Car:
    def __init__(self):
        self.make="Toyota"
        self.model="Corolla"
        self.year="2020"

car=Car()
print(car.make)        
print(car.model)        
print(car.year)  

# If no constructor is defined in a class , Python automatically provides a default constructor that ceates the object without initializing custom attributes.

# 2. Parameterized Constructor:
# accepts argumenrs to initalize the object's attributes with specific values.
class Car:
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year=year

car=Car("Honda", "Civic", 2022)   
print(car.make)     
print(car.model)     
print(car.year)     
