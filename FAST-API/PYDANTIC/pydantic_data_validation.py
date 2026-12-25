from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List,Dict,Optional, Annotated

class Patient(BaseModel):
    # name : str = Field(max_length=50)
    name: Annotated[str,Field(max_length=50,title='Name of the Patient',description='Give the name of the patient in less than 50 chars',example=['Nitish','Amit'])]
    email : EmailStr
    linkedin_url :  AnyUrl
    age : int = Field(gt=0,lt=120)
    weight  : Annotated[float,Field(gt=0,strict=True)]
    # married : bool = False
    married: Annotated[bool,Field(default=None,description='Is the patient married or not')]
    allergies : Annotated[Optional[List[str]], Field(default=None,max_length=5)]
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