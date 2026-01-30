from fastapi import FastAPI,Path,HTTPException,Query
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Optional,Annotated,Literal
app=FastAPI()

class Patient(BaseModel):
    id:Annotated[str,Field(...,description='Id of the patient',examples=['P001'])]
    name:Annotated[str,Field(...,description='Name of the Patient',example='Rahul Kumar')]
    city:Annotated[str,Field(...,description='City of the Patient',example='Delhi')]
    age:Annotated[int,Field(...,gt=0,lt=150,description='Age of the Patient',example=25)]
    gender:Annotated[Literal['Male','Female','Other'],Field(...,description='Gender of the Patient',example='Male')]
    Height:Annotated[float,Field(...,gt=0,lt=10,description='Height of the Patient in feet',example=5.8)]
    Weight:Annotated[float,Field(...,gt=0,lt=120,description='Weight of the Patient in Kg',example=70.0)]



    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.Weight/(self.Height**2))
        return bmi
    
    @computed_field
    @property
    def verdict(self) ->str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif 18.5 <= self.Bmi < 24.9:
            return 'Normal weight'
        elif 25.0 <= self.Bmi <29.9:
            return 'Overweight'
        else:
            return 'Obesity'

class PatientUpdate(BaseModel):
    name:Annotated[Optional[str],Field(default=None)]
    city:Annotated[Optional[str],Field(default=None)]
    age:Annotated[Optional[int],Field(default=None,gt=0)]
    gender:Annotated[Optional[Literal['Male','Female','Other']],Field(default=None)]
    Height:Annotated[Optional[float],Field(default=None,gt=0)]
    Weight:Annotated[Optional[float],Field(default=None,gt=0)]



def load_data():
    with open('patients.json','r') as f:
        data=json.load(f)

    return data



@app.get("/")
def hello():
    return {"message": "Patient Managemant System API"}

@app.get("/about")
def about():
    return {"Message":"A Fully functional Api Patient Managemant Records"}

# Retrive Data
@app.get("/view")
def view():
    data=load_data()
    return data

def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)

# Only Specific data View and PATH Parameter
@app.get('/patient/{patient_id}')
def view_patient(patient_id:str=Path(...,description='id of the patient',example='P001')):
    # Load The patient
    data=load_data()

    if patient_id in data:
        return data[patient_id]
    else:
        # HTTPExecption
        raise HTTPException(status_code=404,detail='Patient Not found')

# Query By Only Specific data
@app.get('/sort')
def sort_patient(sort_by:str=Query(...,description='Sort on the basis of height,Weight or Bmi'),order:str=Query('asc',description='Sort in asc or dsc order')):
    valid_field=['Height',"Weight","Bmi"]

    if sort_by not in valid_field:
        raise HTTPException(status_code=400,detail=f'Invalid field select from{valid_field}')
    
    if order not in ['asc','dsc']:
        raise HTTPException(status_code=400,detail='Invalid order select between asc and desc')

    data=load_data()    

    sort_order=True if order=='dsc' else False

    sorted_data=sorted(data.items(),key=lambda x:x[1][sort_by],reverse=sort_order)

    return {k:v for k,v in sorted_data}



# Add new pointment

@app.post('/create')
def create_patient(patient:Patient):

    # Load existing data
    data=load_data()

    # check if patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400,detail='Patient with this ID already exists')
    
    # Insert new patient to the database
    data[patient.id]=patient.model_dump(exclude=['id'])

    # Save the updated data back to the file
    save_data(data)

    return JSONResponse(status_code=201,content={'message':'Patient created successfully'})

# Update existing patient
@app.put('/update/{patient_id}')
def update_patient(patient_id:str,patient_update:PatientUpdate):
    # Load existing data
    data=load_data()

    # Check if patient exists
    if patient_id not in data:
        raise HTTPException(status_code=404,detail='Patient not found')
    
    # Update the patient data
    existing_patient=data[patient_id]
    update_data=patient_update.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        existing_patient[key]=value

    data[patient_id]=existing_patient

    existing_patient['id']=patient_id
    patient_pydantic=Patient(**existing_patient)
    existing_patient=patient_pydantic.model_dump(exclude=['id'])

    #add this dict back to data
    data[patient_id]=existing_patient
    # Save the updated data back to the file
    save_data(data)

    return JSONResponse(status_code=200,content={'message':'Patient updated successfully'})

# Delete existing patient
@app.delete('/delete/{patient_id}')
def delete_patient(patient_id:str):
    # Load existing data
    data=load_data()

    # Check if patient exists
    if patient_id not in data:
        raise HTTPException(status_code=404,detail='Patient not found')
    
    # Delete the patient
    del data[patient_id]

    # Save the updated data back to the file
    save_data(data)

    return JSONResponse(status_code=200,content={'message':'Patient deleted successfully'})