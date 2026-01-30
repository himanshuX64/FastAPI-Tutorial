from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict ,Optional,Annotated
class Patient(BaseModel):
    name: str
    age: int
    weight:float
    @field_validator('age')
    def check_age(cls, value):
        if value < 0 or value > 100:
            raise ValueError('Age must be between 0 and 100')
        return value

    @field_validator('weight')
    def check_weight(cls, value):
        if value < 0 or value > 120:
            raise ValueError('Weight must be between 0 and 120 kg')
        return value
    
    @field_validator('name')
    @classmethod
    def check_name(cls, value):
        return value.upper()
    
    @field_validator('age',mode='before')
    @classmethod
    def parse_age(cls, value):
        return int(value)

def insert_data(p:Patient):
    print(p.name)
    print(p.age)
    print(p.weight)
    print("Insert")

def update_data(p:Patient):
    print(p.name)
    print(p.age)
    print(p.weight)
    print("update")


pat={'name':'nitish','age':45,'weight':2.5}

pat1=Patient(**pat)


insert_data(pat1)
update_data(pat1)

