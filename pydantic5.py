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


temp=patient1.model_dump(include=['name','age'])
print(temp)
print(type(temp))
temp2=patient1.model_dump_json(exclude={'name':True,'adress':['city','pincode']})
print(temp2)
print(type(temp2))


# smthg.model_dump(exclude_unset=True)   --> if anything is not passed in the dictionary but exists in basemodel with some default value it doesnt not include that during output it will exclude that
