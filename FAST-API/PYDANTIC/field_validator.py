from pydantic import BaseModel, EmailStr, AnyUrl,Field, field_validator
from typing import List,Dict,Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str,str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains=['hdfc.com','icici.com']
        # abc@gmail.com
        domain_name=value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        
        return value


    @field_validator('name',mode='after')
    @classmethod
    def transform_name(cls,value):
        return value.upper()


    @field_validator('age',mode='after')
    @classmethod
    def validate_age(cls,value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100.')


# Hospital has tie up with few banks, so we need to check if a particular patine tbelongs to that bank whom we have tie up with using their email.


patient_info={'name':'Sneha','email':'abc@hdfc.com','linkedin_url':'https://github.com/DNRaina/Learning-Resources/tree/main/8-FASTAPI-BACKEND-FOR-AI','age':'30','weight':56.8,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'456789465'}}  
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