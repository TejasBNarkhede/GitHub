from pydantic import BaseModel,ValidationError,ConfigDict,Field,field_serializer,computed_field,AliasChoices,AliasPath
from enum import Enum
from dataclasses import dataclass
import numpy as np
from typing import Literal,Annotated
from functools import cached_property

class role(Enum):
    USER='user'
    ADMIN='admin'


class userclass(BaseModel):
    model_config=ConfigDict(use_enum_values=True,validate_default=True)
    ROLE:role =role.USER

uc=userclass()
print(uc)
print(uc.model_dump())

###
# validate default

class student(BaseModel):
    model_config=ConfigDict(validate_default=True)
    batch_size:int = Field(default=-5,ge=0)

try:
    student()
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*30)

# coerce_numbers_to_str
class readexcel(BaseModel):
    model_config=ConfigDict(coerce_numbers_to_str=True)
    pin_code:str

print(readexcel(pin_code=123456))

print('-'*30)

# from attributes

@dataclass
class student:
    name:str
    gpa:float

class studentmodel(BaseModel):
    name :str
    gpa:float

raw_student=student(name='ram',gpa=3.9)
try:
    studentmodel.model_validate(raw_student)
except ValidationError as e:
    print(e.errors()[0]['msg'])

class studentmodel1(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    name:str
    gpa:float

print(studentmodel1.model_validate(raw_student))


print('-'*30)

try:
    class Test(BaseModel):
        em:np.ndarray
except Exception as e:
    print(e)


class arraymodel(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    id: str
    em: np.ndarray

    @field_serializer('em', when_used='json')
    def value(self, v: np.ndarray) -> list:
        return v.tolist()


am=arraymodel(id='1',em=np.array([1,2,3]))

print(am)

print(am.model_dump_json())



print('-'*30)
#  next chapter

# computed field

class Areacal(BaseModel):
    width :float
    ratio : float


    @property
    def area(self) ->float :
        return self.width*self.ratio

pr=Areacal(width=5,ratio=5)
print(pr.area)
print(pr.model_dump())

print('-'*30)
# second seniroi after

class Areacal(BaseModel):
    width :float
    ratio : float


    @computed_field
    @cached_property
    def area(self) ->float :
        return self.width*self.ratio

pr=Areacal(width=5,ratio=5)
print(pr.area)
print(pr.model_dump())

# check whether we will be abel to change computed value

print('-'*30)
# class Student(BaseModel):
#     name: str
#     marks: int

#     @computed_field
#     @property
#     def result(self) -> str:
#         return "Pass" if self.marks >= 35 else "Fail"


# s = Student(name="Tejas", marks=80)

# print(s.result)
# print(s.model_dump())


print('-'*30)
from pydantic import BaseModel, computed_field

class Areacal(BaseModel):
    width: float
    ratio: float

    @computed_field
    @property
    def area(self) -> float:
        return self.width * self.ratio

    @area.setter
    def area(self, value: float):
        self.width = value / self.ratio


pr = Areacal(width=5, ratio=5)

print(pr.area)  # Getter

pr.area = 25   # Setter

print(pr.area)
print(pr.model_dump())


print('-'*30)

#    Filed alias

class Aliasstudent(BaseModel):
    first_name :str =Field(alias='firstName')

u=Aliasstudent.model_validate({'firstName':'ram'})

print(u)
print(u.model_dump())
print(u.model_dump(by_alias=True))

try:
    Aliasstudent(first_name='ram')
except ValidationError as e:
    print(e.errors()[0]['msg'])

# get thte validate by name and validate by alias
# accept both attributes

print('-'*30)
class aliasstudent(BaseModel):
    model_config=ConfigDict(validate_by_name=True,validate_by_alias=True)
    first_name:str =Field(alias='firstName')

print(aliasstudent(firstName='ram'))
print(aliasstudent(first_name='ram'))


# aliad choice

class aliaschoiceorder(BaseModel):
    user_id:str= Field(validation_alias=AliasChoices('user_id','uid','userId'))

print('-'*30)
print(aliaschoiceorder.model_validate({'user_id':'ram'}))

print(aliaschoiceorder.model_validate({'uid':'ram'}))

print(aliaschoiceorder.model_validate({'userId':'ram'}))


#alias path

from pydantic import BaseModel, Field, AliasPath, ValidationError

data = {
    'student': {
        'details': {
            'name': 'Tejas','age': 23
        }
    }
}

class Student(BaseModel):

    name: str = Field(
        validation_alias=AliasPath('student', 'details', 'name')
    )

    age: int = Field(
        validation_alias=AliasPath('student', 'details', 'age')
    )


try:
    s = Student(**data)

    print(s.name)
    print(s.age)
    print(s.model_dump())

except ValidationError as e:
    print(e.errors())

print('-'*30)

# before
class upipayment(BaseModel):
    method:Literal['upi']
    upi_id:str

class cardpayment(BaseModel)  :
    method:Literal['card']
    card_number4:str


class order(BaseModel):
    item:str
    payment:upipayment | cardpayment


try:
    order(item='laptop',payment={'method':'upi'})
except ValidationError as e:
    for err in e.errors():
        print(err['loc']," ",err['msg'])



p=Annotated[upipayment |cardpayment , Field(discriminator='method')]


class smartorder(BaseModel):
    item:str
    payment:p


try:
    smartorder(item='laptop',payment={'method':'upi'})
except ValidationError as e:
    for err in e.errors():
        print(err['loc']," ",err['msg'])

print(smartorder(item='laptop',payment={'method':'upi','upi_id':'ram@okaxis'}))