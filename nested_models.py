from pydantic import BaseModel
class Address(BaseModel):
    city:str
    state:str
    pin:str
class Patient(BaseModel):
    name:str
    age:int
    address:Address
address_info={'city':'Delhi','state':'Delhi','pin':'110001'}
address=Address(**address_info)
patient_info={'name':'Aditya','age':34,'address':address}
patient=Patient(**patient_info)
print(patient.name)
print(patient.address.city)
temp=patient.model_dump(include={'name': ..., 'address': {'city'}})
print(temp)