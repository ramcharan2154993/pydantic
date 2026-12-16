from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Optional,Annotated

class Patient(BaseModel):
    name:Annotated[str,Field(max_length=50,title="NAME OF THE PERSON",description='patient name')]
    age:int=Field(gt=0,lt=100)
    email:EmailStr
    github_url:AnyUrl
    cgpa:Annotated[float,Field(strict=True)]
    sub:Annotated[Optional[List[str]],Field(default=None)]
    hobb:List[str]

def insert(pat):
    print(pat.name,pat.age,pat.cgpa,pat.sub,pat.hobb)

p1={'name':'ram','age':20,'email':'ram@mbu.asia','github_url':'http://github.com','cgpa':3.5,'sub':['mat','eng'],'hobb':['cric','book']}
patient1=Patient(**p1)
print(patient1.sub)
insert(patient1)



# from pydantic import BaseModel

# class User(BaseModel):
#     username: str
#     role: str = "student"

# user1 = User(username="Charan")
# user2 = User(username="Rahul", role="admin")

# print(user1)
# print(user2)

# In Pydantic, simply passing the object itself to print(user1) automatically prints out all its field names and values.

# class User(BaseModel):
#      name: str = 'ram'
#      age:int =34

# u1=User()
# print(u1.model_dump())



from pydantic import BaseModel, ValidationError

class Student(BaseModel):
    name: str
    age: int

try:
    student = Student(
        name="Charan",
        age="twenty"
    )

except ValidationError as error:
    print(error.errors())