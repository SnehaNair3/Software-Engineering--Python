from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

app=FastAPI()


class Patient(BaseModel):
    id: Annotated[str,Field(...,description='ID of the patient',examples=['P001'])]
    name: Annotated[str,Field(...,description='Name of the patient')]
    city: Annotated[str,Field(...,description='City where the patient is living')]
    age: Annotated[int,Field(...,gt=0,lt=120,description='Age of the patient')]
    gender: Annotated[Literal['Male','Female','Other'],Field(...,description='Gender of  the patient')]
    height: Annotated[float,Field(...,gt=0,description='Height of the patient in meters')]
    weight: Annotated[float,Field(...,gt=0,description='Weight of the patient in kgs')]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi


    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'



class PatientUpdate(BaseModel):
    name: Annotated[Optional[str],Field(default=None)]
    city: Annotated[Optional[str],Field(default=None)]
    age: Annotated[Optional[int],Field(default=None,gt=0)]
    gender: Annotated[Optional[Literal['Male','Female']],Field(default=None)]
    height: Annotated[Optional[float],Field(default=None,gt=0)]
    weight: Annotated[Optional[float],Field(default=None,gt=0)]

# id is taken as a path parameter, so it does nt come in request body.
# bmi and verdict are computed fields, so didnt include here.

# helper function to load data from json
def load_data():
    with open('patients.json','r') as f:
        data=json.load(f)

    return data    


def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)


@app.get("/")
def hello():
    return {'message':'Patient Management System API'}


@app.get("/about")
def about():
    return {'message':'A fully functional API to manage patient records.'}


@app.get("/view")
def view():
    data=load_data()

    return data

# Path parameter
@app.get("/patient/{patient_id}")
def view_patient(patient_id : str=Path(...,description='ID of the patient in the DB',examples='P001')):
    # load all the patients
    data=load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail='Patient not found')

# Query Parameter
@app.get('/sort')
def sort_patients(sort_by: str = Query(...,description='Sort on the basis of height,weight or bmi'), order: str = Query('asc', description='Sort in ascending or descending order')):
    valid_fields=['height','weight','bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_fields}')

    if order not in ['asc','desc']:
        raise HTTPException(status_code=400, description='Invalid order select between asc and desc')    

    data=load_data()

    sort_order=True if order =='desc' else False
    sorted_data=sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=sort_order)

    return sorted_data     



@app.post('/create')
def create_patient(patient : Patient):
    # load existing data
    data=load_data()

    # check if the patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400,detail='Patient already exist.')

    # New patient add to the database.
    # data is a python dict but patient  is a pydantic model. To add this pydantic model into a python dict, we need to first convert patient pydantic model object into a python dict
    data[patient.id]=patient.model_dump(exclude=['id'])
    # id excluded because 'id' is te=he key and others are value in the Python dict for a patient.

     # save into the json file
    save_data(data)

    return JSONResponse(status_code=201, content={'message':'Patient created'})




@app.put('/edit/{patient_id}')
def update_patient(patient_id: str,patient_update: PatientUpdate):
    data=load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail='Patient not found.')

    existing_patient_info=data[patient_id]

    # patient_update is now a pydantic object- we need to convert it to python dict first to extract the info in patient_update.

    updated_patient_info=patient_update.model_dump(exclude_unset=True)
    # only fields with values will be converted to dict.

    for key,value in updated_patient_info.items():
        existing_patient_info[key]=value

    # as weight and height changes, computed fields bmi and verdict also changes.
    # For that, create a pydantic object OF Patient with the existing/updated patient info, so that while creating a Patient pydantic object, the computed fields bmi and verdict values will be calculated again.
    # existing_patient_info -> pydantic object  -> updated bmi + verdict  
    # No field id present in existing info, so we nn=eed to add id.
    existing_patient_info['id']=patient_id
    patient_pydantic_object=Patient(**existing_patient_info)
    

    #  pydantic object -> convert again to dict
    existing_patient_info=patient_pydantic_object.model_dump(exclude='id')
    # id not present in existig info, so remove id field.


    #  add this dict to data 
    data[patient_id]= existing_patient_info   

    # save data
    save_data(data)

    return JSONResponse(status_code=200, content={'message':'Patient updated.'})



@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    data=load_data()

    if  patient_id not in data:
        raise HTTPException(status_code=404,detail='Patient not found.')

    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200, content={'message':'Patient deleted.'})
    




    
# uvicorn app:app --reload 
# .\.myvenv\Scripts\Activate.ps1