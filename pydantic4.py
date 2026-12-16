# NESTED MODELS
# USED OF BETTER ARRANGEMENT,CODE REUSABILITY,READABILITY,VALIDATION

from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Optional,Annotated
class Adress(BaseModel):
    city:str
    state:str
    pincode:int

class Patient(BaseModel):
    name:Annotated[str,Field(max_length=50,title="NAME OF THE PERSON",description='patient name')]
    age:int=Field(gt=0,lt=100)
    email:EmailStr
    adress:Adress
ad={'city':'nellore','state':'Andhrapradhesh','pincode':524002}
adress1=Adress(**ad)
p1={'name':'ram','age':20,'email':'ram@mbu.asia','adress':adress1}
patient1=Patient(**p1)
print(patient1)
print(patient1.adress)
print(patient1.adress.city)

