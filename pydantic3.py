# ABOUT FIELD VALIDATIONS


from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,ValidationError,model_validator,computed_field
from typing import List,Optional,Annotated

class Patient(BaseModel):
    name:Annotated[str,Field(max_length=50,title="NAME OF THE PERSON",description='patient name')]
    age:int=Field(gt=0,lt=100)
    email:EmailStr
    github_url:AnyUrl
    cgpa:Annotated[float,Field(strict=True)]
    sub:Annotated[Optional[List[str]],Field(default=None)]
    hobb:List[str]

    @field_validator('email')
    @classmethod
    def email_check(cls,value):

        domain_name=value.split('@')[-1]
        if domain_name in ['hdfc.com','icici.com']:
            return value
        else:
            raise ValueError("Not in perfect domain")

    @field_validator('age',mode='before')
    @classmethod
    def age_check(cls,value):

        if 0<value<100:
            return value
        else:
            raise ValueError("Not in perfect age")


    @model_validator(mode='after')
    def old(cls,model):
        if model.age>60 and 'emergency' not in model.hobb:
            raise ValueError("Need emergency contact since age is > 60")
        return model


    @computed_field
    @property
    def total_cgpa(self) -> float:
        return self.cgpa*10



def insert(pat):
    print(pat.name,pat.age,pat.cgpa,pat.sub,pat.hobb)

p1={'name':'ram','age':8,'email':'ram@hdfc.com','github_url':'http://github.com','cgpa':3.5,'sub':['mat','eng'],'hobb':['cric','book']}
patient1=Patient(**p1)
print(patient1.sub)
print(patient1.total_cgpa)
insert(patient1)
