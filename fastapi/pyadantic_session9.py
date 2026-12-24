from pydantic import BaseModel,ValidationError,ConfigDict

# ignore -configdict
class simpleconfigdict(BaseModel):
    temperature :float=0.7

cfg=simpleconfigdict(temperature=1.0)
print(cfg)


#forbrid
class simpleconfigdict1(BaseModel):
    model_config=ConfigDict(extra='forbid')
    temperature:float=0.7

try:
    simpleconfigdict1(temperature=1.0,degree=1.0)
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*30)
# allow

class simpleconfigdict2(BaseModel):
    model_config=ConfigDict(extra='allow')
    temperature:float=0.7

s=simpleconfigdict2(temperature=1.0)
print(s)


print('-'*30)

# strict =True
# strict mode vs lax mode coercion

class strictmode(BaseModel):
    model_config=ConfigDict(strict=True)
    age:int
    active:bool

try:
    strictmode(age='21',active=1)
except ValidationError as e:
    for err in e.errors():
        print(err['loc'],"",err['msg'])


print('-'*30)
# validation with model validate

try:
    simpleconfigdict2.model_validate({'temperature':'12.0'},strict=True,)
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*30)


# validate assignment =True
class mutuablestudent(BaseModel):
    name:str
    age:int

ms=mutuablestudent(name='ram',age=22)
print(ms)
ms.age='not age'
print(ms)


print('-'*30)

# validate assignment =True
class fixedstudent(BaseModel):
    model_config=ConfigDict(validate_assignment=True)
    name:str
    age:int

ms=fixedstudent(name='ram',age=22)
print(ms)
print('-'*10)
ms.age='21'
print(ms)
print('-'*10)
try:
 ms.age='not age'
 print(ms)
except ValidationError as e:
    print(e.errors()[0]['msg'])


print('-'*30)

# frozen =True
class frozenstudent(BaseModel):
    model_config=ConfigDict(frozen=True)
    name:str
    age:int

fs=frozenstudent(name='ram',age=21)
print(fs)

try:
    fs.age=30
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*10)

# model_copy

fs1=fs.model_copy(update={'age':22})
print(fs1)
print(fs)
print('-'*10)
# deep copy
class bagpack(BaseModel):
    tags:list[str]

b=bagpack(tags=['ai'])
print(b)
print('-'*10)
b_deep=b.model_copy(deep=True)
b_shallow=b.model_copy()
b_deep.tags.append('ml')
print(b_deep)
print(b)
print(b_shallow)

print('-'*30)


# Issue:
# if you used model_copy(update...)
# then it skip update validation.

# tell me how to enable this validation
 
print('-'*30)

# model convience flags

class user(BaseModel):
    model_config=ConfigDict(
        str_strip_whitespace=True,str_min_length=2,
        str_to_upper=True
    )
    username:str
    city:str


print(user(username='  ram  ',city='  mumbai '))


###
#use_enum_value =True
#validate_default=True
#coerce_numbers_to_str=True
#from_attributes=True
#arbitrary_types_allowed=True
 
print('-'*30)
#use_enum_value =True
from pydantic import BaseModel, ConfigDict
from enum import Enum

class Status(Enum):
    ACTIVE = 'active'
    INACTIVE = 'inactive'

class Student(BaseModel):
    model_config = ConfigDict(use_enum_values=True)

    status: Status

s = Student(status=Status.ACTIVE)

print(s.status)
print(type(s.status))

 
print('-'*30)

#validate_default=True
class Student(BaseModel):
    model_config = ConfigDict(validate_default=True)

    age: int = '23'

s = Student()

print(s.age)
print(type(s.age))


print('-'*30)
#coerce_numbers_to_str=True
class Student(BaseModel):
    model_config = ConfigDict(coerce_numbers_to_str=True)

    name: str
    mobile: str

s = Student(
    name=123,
    mobile=9876543210
)

print(s)

print('-'*30)
#from_attributes=True
class StudentData:
    def __init__(self):
        self.name = 'Tejas'
        self.age = 23

class Student(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    age: int

obj = StudentData()

s = Student.model_validate(obj)

print(s)


print('-'*30)
#arbitrary_types_allowed=True
class Company:
    def __init__(self, name):
        self.name = name

class Student(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str
    company: Company

c = Company('Google')

s = Student(
    name='Tejas',
    company=c
)

print(s.name)
print(s.company.name)


