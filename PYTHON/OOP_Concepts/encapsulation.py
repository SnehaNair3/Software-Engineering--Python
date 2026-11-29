
# The idea of encapsulation is to bind the data members and methods into a single unit.

class Employee:
    def __init__(self,name,salary):
        self.name=name    # public attribute
        self.__salary=salary   # private attribute  - cannot be accessed directly.

emp=Employee("Fedrick", 50000)   
print(emp.name)
# print(emp.__salary)    ERROR 

# WHY DO WE NEED ENCAPSULATION ?
# Protects data from unauthorized access.
# Controls data updates using getter/setter methods
# Enhances modularity bu hiding internal implementation details.


# Access Specifiers
# Access specifiers define how class members ( variables and methods) can be accessed from outsode the class.
# They help in maintaining encapsulation by controlling the visibility of data.
# There are 3 types of access specifiers:
# Public
# Protected
# Private

# 1. Public Members
# Public members are variables or methods that can be accessed
# from anywhere within the class, outside the class, or from other modules.
# By default, all members in Python are public.
# They are defined without any nderscore prefix (eg., self.name)
class Employee:
    def __init__(self,name):
        self.name=name  # public attribute

    def display_name(self):  # public method
        print(self.name)

emp=Employee("John")    
emp.display_name() # Accessible
print(emp.name)    # Accessible


# 2. Protected members
# Protected members are variables or methods that are intended to be accessed only withn the class and its subclasses.
# In Python,protected members are defined witha single underscore
# (self._name)
class Employee:
    def __init__(self,name,age):
        self.name=name  # public
        self._age=age    # protected

class SubEmployee(Employee):
    def show_age(self):
        print("Age :  ",self._age)  # Accessible in subclass  

emp=SubEmployee("Ross", 30) 
print(emp.name)           # Public accessible
emp.show_age()            # Protected accessed through subclass


# 3. Private members
# Private members are variables or methods that cannot be accessed directly from outside the class.
# In python, private members are defined with a double underscore ( Eg., self.__salary)
class Employee:
    def __init__(self,name,salary):
        self.name=name  # public
        self.__salary=salary  #  private

    def show_salary(self):
        print("Salary: ",self.__salary)    

emp=Employee("Robert", 60000)
print(emp.name)   # Public accessible
emp.show_salary()  # Accessing private correctly
# print(emp.__salary)    # Error: Not accessible directly


# Example
class BankAccount:
    def __init__(self):
        self.balance=1000

    def _show_balance(self):
        print(f"Balance: ₹{self.balance}")   # Protected method

    def __update_balance(self ,amount):
        self.balance+=amount                # Private method

    def deposit(self,amount):
        if amount >0:
            self.__update_balance(amount)   # Accessing private method
            self._show_balance()            # Accessing protected method
        else:
            print("Invalid deposit amount!")     

account=BankAccount()
account._show_balance()   
# account.__update_balance(500)  # Error: private method
account.deposit(500)     




# Getter and Setter Methods
# Getter and setter methods are used o access and modify private attributes safely.
class Employee:
    def __init__(self):
        self.__salary=50000   # Private attribute

    def get_salary(self):  # Getter method
        return self.__salary                

    def set_salary(self,amount):  # Setter method
        if amount > 0:
            self.__salary=amount
        else:
            print("Invalid salary amount!")   

emp=Employee()
print(emp.get_salary())    

emp.set_salary(60000)
print(emp.get_salary())