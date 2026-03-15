from pydantic import BaseModel,EmailStr,Field,field_validator,model_validator
from typing import List,Dict,Optional
class Patient(BaseModel):
    age:int=Field(gt=18,lt=600)#for data validation age in range 18-60
    name:str
    email:EmailStr
    weight:int
    married:bool
    allergies:list[str]
    contact:Optional[dict[str,str]]=None
    @field_validator('name')
    def transform(cls,value):
        return value.upper()
    @model_validator(mode='after')
    def validate_emergency_no(cls,model):
        if model.age>70 and "emergency_contact" not in model.contact:
            raise ValueError("patiend with age>70 need emergency number")
        else:
            return model
patient_info={'name':'Aditya','age':34,'email':'adi123@gmail.com','weight':45,'married':0,'allergies':['dust','pollen'],'contact':{'mobile':'9761477199','email':'adijaat73@gmail.com'}}
patient1=Patient(**patient_info)
def insert_patient_data(patient:Patient):
    print(patient1)

insert_patient_data(patient1)