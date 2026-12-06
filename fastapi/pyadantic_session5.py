from datetime import date
from uuid import UUID
from pydantic import BaseModel

# importing data
class student(BaseModel):
    name: str
    id:UUID
    dob:date
    gpa :float

# imput as a dictionnary
raw_dict={
    'id' :'21e4474d-9d9c-4bae-a225-8f36f1f43ec2',
    'name' : "Ram",
    'dob':'2000-12-10',
    'gpa':'3.8'

}
s1=student.model_validate(raw_dict)
print(s1)
print(type(s1))

print("-"*50)
# input as json
raw_json='{"id" :"21e4474d-9d9c-4bae-a225-8f36f1f43ec2","name" : "Ram","dob":"2000-12-10","gpa":"3.8"}'

s2=student.model_validate_json(raw_json)
print(s2)
print(type(s2))

print("-"*50)
# Exporting data form LLm

py_dict=s1.model_dump()
print(py_dict)
print(type(py_dict))
print(py_dict['dob'])
print(type(py_dict['dob']))

print("-"*30)
json_safe_dict=s1.model_dump(mode='json')
print(json_safe_dict)
print(json_safe_dict['dob'])
print(type(json_safe_dict['dob']))

print("-"*30)

json_text=s1.model_dump_json(indent=2)
print(json_text)

print("-"*50)

# filtering Exports

class userprofile(BaseModel):
    username:str
    email:str
    role :str='Student'
    bio:str | None=None
    phone:str |None=None  

u=userprofile(username='Ram',email='ram@gmail.com',bio=None)

print(u)
print(u.model_dump())

print("-"*20)
print(u.model_dump(include={'username','role'}))

print("-"*20)
print(u.model_dump(exclude={'email'}))
print("-"*20)
print(u.model_dump(exclude_none=True))
print("-"*20)
print(u.model_dump(exclude_defaults=True))
print("-"*20) 
print(u.model_dump(exclude_unset=True))

print("-"*50) 
#Reading  JSON File
from datetime import date
from pydantic import BaseModel,TypeAdapter
from uuid import UUID
from pathlib import Path

class studentrecord(BaseModel):
    id:UUID
    name:str
    date_of_birth :date
    gpa :float
    course :str 
    department :str
    fees_paid: bool

# reading data file
r_json = Path(r"C:\GitHub\fastapi\data\students.json").read_text()

print(r_json)
print("-"*50)
# Adapter creation
stud_adapter=TypeAdapter(list[studentrecord])

students=stud_adapter.validate_json(r_json)
print(students)

for s in students:
    print(f'name :{s.name}, course :{s.course}')

print("-"*50)
# nested model

from pydantic import BaseModel

class Address(BaseModel):
    city :str
    pincode :str

class student(BaseModel):
    name: str
    address:Address

s1=student(name='Tejas',address={'city':'pune','pincode':'411111'})

print(s1)
print(s1.address.city)
print("-"*15)
print(s1.model_dump())
print("-"*15)
print(s1.model_dump(exclude={'address':'pincode'}))


print("-"*50)
class OrderItem(BaseModel):
    name:str
    price :float
    internal_cost : float

class order(BaseModel):
    customer :str
    items :list[OrderItem]

o=order(customer='Ram',items=[
    {"name":"Book","price":500 ,"internal_cost" : 200},
    {"name":"Pen","price":500 ,"internal_cost": 200}
                             
 ])
print(o)
print("-"*15)
print(o.model_dump())
print("-"*15)
print(o.model_dump(exclude={'items':{'__all__internal_cost'}}))


