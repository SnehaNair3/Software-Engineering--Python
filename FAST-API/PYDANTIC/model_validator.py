from pydantic import BaseModel, EmailStr, AnyUrl,Field, model_validator
from typing import List,Dict,Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str,str]


    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age > 60 and 'emergency' not  in model.contact_details:
            raise ValueError('Patients older than  60 must have mergency contact number.')
        else:
            return model



patient_info={'name':'Sneha','email':'abc@hdfc.com','linkedin_url':'https://github.com/DNRaina/Learning-Resources/tree/main/8-FASTAPI-BACKEND-FOR-AI','age':'78','weight':56.8,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'456789465','emergency':'345678375'}}  
patient1=Patient(**patient_info)

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.allergies)
    print('Inserted')

insert_patient_data(patient1)    