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


