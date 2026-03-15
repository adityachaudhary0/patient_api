from fastapi import FastAPI,Path,HTTPException,Query
from typing import Annotated, Literal,Optional
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
class Patient(BaseModel):
    id:Annotated[str, Field(...,description="ID of the patient",example="P001")]
    name:Annotated[str, Field(...,description="Name of the patient",example="Aditya")]
    city:Annotated[str, Field(...,description="City of the patient",example="gzb")]
    age:Annotated[int, Field(...,gt=0,lt=120,description="Age of the patient",example=30)]
    gender:Annotated[Literal["Male", "Female","other"], Field(...,description="Gender of the patient",example="Male")]
    weight:Annotated[float, Field(...,description="Weight of the patient in kg",example=70)]
    height:Annotated[float, Field(...,description="Height of the patient in cm",example=175)]
    @computed_field
    @property  #it is used to define a method as a property, allowing you to access it like an attribute without parentheses.
    def bmi(self)->float:
        bmi=self.weight/(self.height/100)**2
        return round(bmi,2)
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi<18.5:
            return "Underweight"
        elif 18.5<=self.bmi<25:
            return "Normal weight"
        elif 25<=self.bmi<30:
            return "Overweight"
        else:
            return "Obese"
class update_patient(BaseModel):
    name:Annotated[Optional[str], Field(default=None)]
    city:Annotated[Optional[str], Field(Field(default=None))]
    age:Annotated[Optional[int], Field(default=None,gt=0,lt=120)]
    gender:Annotated[Optional[Literal["Male", "Female","other"]], Field(default=None)]
    weight:Annotated[Optional[float], Field(default=None,gt=0)]
    height:Annotated[Optional[float], Field(default=None,gt=0)]



app=FastAPI()

#now we will create a function to retrive from the jason
def load_data():
    with open('pasents.json','r') as f:
        data=json.load(f)
    return data
def save_data(data):
    with open('pasents.json','w') as f:
        json.dump(data,f)



@app.get('/')
def hello():
    return {'message':'Patient Management System'}


@app.get('/about')
def about():
    return{'message':'A fully functional API to manage patent records'}

#now we will create a end point to view the data 
@app.get('/view')
def view():
    data=load_data()
    return data


@app.get('/patient/{patient_id}')
def view_patient(patient_id:str=Path(...,description='ID of the patient in the data base',examples={'P001': {'value': 'P001'}})):
    data=load_data()
    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(status_code=404,detail="Patient not found")


#implementation of query parameters
@app.get('/sort')
def sort_patients(sort_by:str=Query(...,description="sort on the basis of height,weight,bmi"),order:str=Query(description="sort in asc or desc order")):
    valid_fields=['weight','height','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"Invalid field select from the {valid_fields}")
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail="Invalid order select from asc and desc")
    data=load_data()
    sort_order=True  if order=="desc" else False
    sorted_data=sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=sort_order)
    return sorted_data
@app.post('/create')
def create_patient(patient:Patient):
    #load existing data 
    data=load_data()
    #check if patient id already exists
    if patient.id in data:
        raise HTTPException(status_code=400,detail="Patient with this ID already exists")
    
    #our data is is python dict but patient is pydantic so we will convert it into dict
    data[patient.id]=patient.model_dump(exclude={'id'})
    #add new patientto the data
    save_data(data)
    return JSONResponse(content={"message":"Patient created successfully"},status_code=201)

@app.put('/edit/{patient_id}')
def update_patient(patient_id:str,patient:update_patient):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail='Patient not found')
    current_patient_data=data[patient_id]
    updated_patient_dic=patient.model_dump(exclude_unset=True)#exclude_unset=True sirf unhi ko lege jo user ne set kiya jo default ha unko chhod dega 
    for key,val in updated_patient_dic.items():
        current_patient_data[key]=val
    """
     jo value ai bo to update hogi but if we get weight and height then bmi and verdict will 
    also change so what we will do current_patient_data-->pydantic than ye  dubara  bmi and verdict nikalega
    with updated values

    """
    current_patient_data['id']=patient_id
    pydantic_current_data=Patient(**current_patient_data)#it will give error because this does not contain patient id but it i srequired in patient pydantic 
                                                        #so we will add id first 
    current_patient_data=pydantic_current_data.model_dump(exclude='id')
    data[patient_id]=current_patient_data
    save_data(data)
    return JSONResponse(status_code=200,content="Patient updated")
@app.delete('/delete/{patient_id}')
def delete_patient(patient_id:str):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail='Patient not found')
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200,content="Patient deleted")