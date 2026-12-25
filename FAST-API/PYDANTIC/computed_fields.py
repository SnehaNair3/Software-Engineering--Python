from pydantic import BaseModel, EmailStr, computed_field
from typing import List,Dict,Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float #kg
    height: float  # meters
    married: bool
    allergies: List[str]
    contact_details: Dict[str,str]


    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi= round(self.weight/(self.height**2),2)
        return bmi




patient_info={'name':'Sneha','email':'abc@hdfc.com','linkedin_url':'https://github.com/DNRaina/Learning-Resources/tree/main/8-FASTAPI-BACKEND-FOR-AI','age':'78','weight':50.0,'height':1.65,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'456789465','emergency':'345678375'}}  
patient1=Patient(**patient_info)

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.allergies)
    print('BMI : ',patient.calculate_bmi)
    print('Inserted')

insert_patient_data(patient1)   
