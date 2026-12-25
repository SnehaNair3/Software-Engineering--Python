from pydantic import BaseModel


class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str = 'Female'
    age: int
    address: Address



address_dict={'city':'Kochi','state':'Kerala','pin':'560897'}
address1=Address(**address_dict) # ** unpacking dictionary

patient_dict={'name':'Sneha','age':25,'address':address1}
patient1=Patient(**patient_dict)

# Serialization

# Pydantic model to Python dict
temp = patient1.model_dump()  
print(temp)
print(type(temp))

# Pydantic model to JSON
py_json= patient1.model_dump_json()
print(py_json)
print(type(py_json))

# More control over the export
temp2 = patient1.model_dump(include=['name','gender'])  
print(temp2)

temp3 = patient1.model_dump(exclude=['address'])  
print(temp3) 

temp4 = patient1.model_dump(exclude={'address':['state']})  
print(temp4) 

temp5 = patient1.model_dump(exclude_unset=True)  
print(temp5) 
# exclude_unset - all those files which are nt set a  value during the object creation process (if we had given a default value - we may not set a value during obj creation) wont be exported.