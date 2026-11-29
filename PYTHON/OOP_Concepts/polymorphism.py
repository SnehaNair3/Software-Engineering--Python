
# Polymorphism means many forms and
# allows the same method,function or operator 
# to behave differently depending on the object or data it works with.

# Example
# In an online paymeny system, 
# different payment methods such as CreditCard, UPI, Wallet, NetBanking
# all use the same ProcessPayment() method.
# The method name remains the same, but each payment type perform its own specific payment process.

# Types of Polymorphism
# Polymorphism refers to the abiity of a method or operation to behave differently based on the object or context.
# It mainly includes compile-time(method overloading) and run-time polymorphism(method overriding).

# 1. Compile-time Polymorphism
# static polymorphism
# occurs when the method or operator to be executed is determined before the program execution.
# Python does not directly support traditional compile-time method overloading.

# This code demonstrates overloading-like behavior using variable length arguements.
class Calculator:
    def add(self,*numbers):
        return sum(numbers)

calc=Calculator()
print(calc.add(5))    
print(calc.add(5,10))    
print(calc.add(5,10,15))    


# 2. Runtime Polymorphism (Overriding)
# also known as dynamic polymorphism
# occurs when the method implementation is determined during program execution based on the actual object.
# Python achieves this through method over riding,
# where child classes provide their own implementations of inherited classes.

# The following code demonstrates runtime polymorphism using method overriding.
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")        

animals=[Dog(), Cat(), Animal()]  

for animal in animals:
    animal.sound()


# Built-in Functions
# Python's built-in functions like  len() and max() are polymorphic
# because they work with diff data types 
# # and return values based on the type of object passed.
print(len("Hello"))
print(len([1,2,3,4]))

print(max(1,3,2))
print(max("a","z","m"))


# Polymorphism in FunctionsPolymorphism in Functions
class Pen:
    def use(self):
        return "Writing"

class Eraser:
    def use(self):
        return "Erasing"

def perform_task(tool):
    print(tool.use())    

perform_task(Pen())    
perform_task(Eraser())    


# Polymorphism in Operators
print(5+10)
print("Hello " + "World")
print([1,2]+[3,4])
