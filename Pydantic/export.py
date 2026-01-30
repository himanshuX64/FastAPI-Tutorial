from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict ,Optional,Annotated
class Patient(BaseModel):
    name: str
    age: int
    weight:float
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


pat={'name':'nitish','age':'85','weight':2.5}

pat1=Patient(**pat)

temp=pat1.model_dump_json()  # Exporting data to JSON format include=['name'])
print(temp)
print(type(temp))

# insert_data(pat1)
# update_data(pat1)

