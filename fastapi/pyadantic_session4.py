# Literal
from typing import Literal
from pydantic import BaseModel,ValidationError
class student(BaseModel):
    name :str
    mode :Literal['online','offline']

s1=student(name='Ram',mode='offline')
print(s1)

try:
    student(name='Ram',mode='xyz')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

print('-'*50)

from enum import StrEnum
from pydantic import BaseModel,ValidationError

class FeesStatus(StrEnum):
    PENDING='pending'
    PAID ='paid'
    FAILED='failed'

class studentBWT(BaseModel):
    name:str
    status:FeesStatus

f1=studentBWT(name='Ram',status=FeesStatus.PAID)
print(f1)

f1=studentBWT(name='Ram',status='pending')
print(f1)
print(f1.status.value)

try:
    studentBWT(name='Ram',status='xyz')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

# UUID Validation
from pydantic import BaseModel,ValidationError
from uuid import UUID,uuid4

class user(BaseModel):
    id : UUID
    name :str

u=user(id='21e4474d-9d9c-4bae-a225-8f36f1f43ec2',name='Ram')
print(u)

# Invalid 


try:
    user(name='Ram',id='xyz')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])


# Date validation
from pydantic import BaseModel,ValidationError,PastDate,FutureDate
from datetime import date

# pastdate
class person(BaseModel):
    name:str
    dob:PastDate

p=person(name='ram',dob='2000-10-20')
print(p)

# invalid seniroo
try:
    person(name='ram',dob='2100-10-20')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

# futuredate example

class person(BaseModel):
    name:str
    dob:FutureDate

p=person(name='ram',dob='2100-10-20')
print(p)

# invalid seniroo
try:
    person(name='ram',dob='2000-10-20')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

print('-'*50)
##Awaredatetime validation

from pydantic import BaseModel,ValidationError,AwareDatetime

class loginevent(BaseModel):
    user:str
    login_time:AwareDatetime

# valid
l=loginevent(user='Ram',login_time="2026-11-12T18:00:00+05:30")
print(l)

l=loginevent(user='Ram',login_time="2026-11-12T18:00:00Z")
print(l)

# invalid seniro
try:
    loginevent(user='Ram',login_time="2026-11-12T18:00:00")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

#secretstr

from pydantic import BaseModel,ValidationError,SecretStr

class applogin(BaseModel):
    username:str
    password:SecretStr

login=applogin(username='bwtuser',password='Tejas')
print(login)
print('-'*20)
print(login.model_dump())

print(login.password.get_secret_value())

#HTTP URl
from pydantic import BaseModel,ValidationError,HttpUrl

class website(BaseModel):
    name:str
    url:HttpUrl

w= website(name='google',url='https://www.google.com')
print(w)

try:
  website(name='google',url='http://www.google.com')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

# invlaid seniro
try:
  website(name='google',url='dsfsgdfgdsfgsd')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

# invlaid seniro
try:
  website(name='google',url='www.google.com')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

# invlaid seniro
try:
  website(name='google',url='google.com')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

# Emailstr

from pydantic import BaseModel,ValidationError,EmailStr

class contact(BaseModel):
    name:str
    email:EmailStr

w=contact(name='Ram',email='ram@gamil.com')
print(w)

# invalid seniro
try:
  contact(name='Ram',email='gamil.com')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

# File path

from pydantic import BaseModel,ValidationError,FilePath

class DataLoader(BaseModel):
    file :FilePath

l=DataLoader(file='fastapi/pyadantic_session4.py')
print(l)

# invalid seniro
try:
  DataLoader(file='dsfsdgsgsg')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

# BytesSize

from pydantic import BaseModel,ValidationError,ByteSize

class serverconfig(BaseModel):
    ram:ByteSize

s=serverconfig(ram='5GB')

print(s)
print(s.ram.human_readable())

# json
from pydantic import BaseModel,ValidationError,Json
class config(BaseModel):
    settings:Json[dict[str,int]]

val = '{"age":10,"class":12}'

c=config(settings=val)
print(c)