
def insert_patient_data(name,age):
    print(name)
    print(age)
    print('Inserted into database.')

insert_patient_data('Sneha','thirty')    

# Name should be in string
# age should be in int.
# But here it can be any data type - no validation.
# In python - dynamic typing 
# No static typing like C++ and Java


def insert_patient_data(name : str,age : int):
    print(name)
    print(age)
    print('Inserted into database.')

insert_patient_data('Sneha',30)  
insert_patient_data('Sneha','30')   # still it doesnt give any error.
# So type hunting is not an optimal solution.


# Enforcing data validation
def insert_patient_data(name : str,age : int):

    if type(name)== str and type(age) == int:
      if age < 0:
          raise ValueError('Age cant be negative.')
      else:
          print(name)
          print(age)
          print('Inserted into database.')
    else:
        raise TypeError('Incorrect data type.')  

insert_patient_data('Sneha',30)  # ✅
insert_patient_data('Sneha','30') # ❌ error 
# But this is not scalable
# For update function als- we need to rewrite the same logic.

# There is no type validation in Python by default.
# Hence a lot of boiler plate code/ manual code to be written to enforce type validation in Python.

