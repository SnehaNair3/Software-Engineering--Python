from pydantic import BaseModel


class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address

address_dict={'city':'Kochi','state':'Kerala','pin':'560897'}
address1=Address(**address_dict) # ** unpacking dictionary

patient_dict={'name':'Sneha','gender':'Female','age':25,'address':address1}
patient1=Patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address.pin)
print(patient1.address.state)
