import numpy as np
from fastapi import FastAPI,HTTPException
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Optional,Annotated,Literal
import pandas as pd
import pickle

#import the ml model
with open('model.pkl','rb') as f:
    model=pickle.load(f)

app=FastAPI()

# pydantic models to validate the request and response bodys
class UserInput(BaseModel):
    age:Annotated[int,Field(...,gt=0,lt=120,description='Age of the User',example=45)]
    weight:Annotated[float,Field(...,gt=0,description='Weight of the User in Kg',example=70.0)]
    height:Annotated[float,Field(...,gt=0,description='Height of the User in cm',example=170.0)]
    income_lpa:Annotated[float,Field(...,gt=0,description='Income of the User in LPA',example=5.0)]
    smoker:Annotated[bool,Field(...,description='Whether the User is a Smoker or not',example=False)]
    city:Annotated[str,Field(...,description='City of the User',example='Bangalore')]
    occupation:Annotated[Literal['retired','freelancer','student','government_job','business_owner','unemployed','private_job'],Field(...,description='Occupation of the User',example='Engineer')]

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight /(self.height** 2)
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return 'high'
        elif self.smoker or self.bmi > 27:
            return 'medium'
        else:
            return 'low'
        
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return 'young'
        elif self.age < 45:
            return 'adult'
        elif self.age < 60:
            return 'middle_aged'
        return 'senior'
    
@app.post("/predict")
def predict_premium(data:UserInput):

    input_df=pd.DataFrame([{
        'bmi':data.bmi,
        'lifestyle_risk':data.lifestyle_risk,
        'age_group':data.age_group,
        'income_lpa':data.income_lpa,
        'city':data.city,
        'occupation':data.occupation
    }])

    prediction=model.predict(input_df)[0]

    return JSONResponse(status_code=200,content={"predicted_premium":prediction})