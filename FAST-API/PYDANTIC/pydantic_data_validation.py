from pydantic import BaseModel, EmailStr, AnyUrl
from typing import List,Dict,Optional

class Patient(BaseModel):
    name : str
    email : EmailStr
    linkedin_url :  AnyUrl
    age : int
    weight  : float
    married : bool = False
    allergies : Optional[List[str]] = None
    contact_details : Dict[str,str]


patient_info={'name':'Sneha','email':'abc@gmail.com','linkedin_url':'https://github.com/DNRaina/Learning-Resources/tree/main/8-FASTAPI-BACKEND-FOR-AI','age':30,'weight':56.8,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'456789465'}}  
patient1=Patient(**patient_info)

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.allergies)
    print('Inserted')

insert_patient_data(patient1)

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('Updated')

update_patient_data(patient1)   