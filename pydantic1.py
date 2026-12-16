from pydantic import BaseModel

class Patient(BaseModel):
    name:str
    age:int

def insert_details(patient):
    print(patient.name)
    print(patient.age)


patient1={'name':'ram','age':'20'}
p1=Patient(**patient1)
insert_details(p1)
print(type(p1.age))