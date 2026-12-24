from pydantic import BaseModel
from typing import List,Dict, Optional

class Patient(BaseModel):
    name : str
    age : int
    weight: float  = 50.0
    married: Optional[bool]
    allergies:Optional[List[str]] = None  # Why List[] instead of list(), to validate the data type of the members within the list also. 
    contact_details:Dict[str,str]   # Why Dict[][] instaed of dict() , to validate the data type of teh members present within the dictionary.

# By default, all the above fields are required.
# So to make the fields optional as per our need, Optional[] is used.
# Give the optional value a default value that is None.

# Create pydantic model object  
patient_info={'name':'Sneha','age':30,'married':True,'allergies':['pollen','dust'],'contact_details':{'email':'abc@gmail.com','phone':'456789465'}}  
# age:'30' will be converted to 30 - no error returned.

patient1=Patient(**patient_info)

# Send the pydantic model object into a function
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