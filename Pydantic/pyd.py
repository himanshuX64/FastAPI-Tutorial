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


insert_data(pat1)
update_data(pat1)


# class Patient(BaseModel):
#     name: str =Annotated[str,Field(min_length=3 ,max_length=50, description="Name must be between 3 to 50 characters")]
#     age: int
#     weight:float=Field(gt=0 ,lt=1000, description="Weight must be greater than zero")
#     married : bool =False
#     allergies : Optional[List[str]] = Field(max_length=5, description="Maximum 5 allergies allowed")
#     contact : Dict[str,str]

# def insert_data(p:Patient):
#     # print(p.name) 
#     # print(p.email)
#     print(p.weight)
#     # print(p.contact)
#     # print(p.allergies)
#     # print(p.married)
#     print("Insert")

# def update_data(p:Patient):
#     print(p.name)
#     print(p.age)
#     print(p.weight)
#     print("update")

# def delete_data(p:Patient):
#     print(p.name)
#     print("delete")

# def fetch_data(p:Patient):
#     print(p.name)
#     print("fetch")


# patient_info={'name':'Hiamnshu','age':78,'weight':48,'contact':{'email':'himanshukumar51667@gmail.com','address':'Siwan Bihar'}}

# pat=Patient(**patient_info)

insert_data(pat1)