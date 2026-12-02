# before Pydantic
class student:
    def __init__(self,name:str,age:int,gpa :float):
        self.name=name
        self.age=age
        self.gpa=gpa

s=student(name=99,age='twenty',gpa=False)
print(s.name,'',s.age,'',s.gpa)


print('-'*20)
# after Pydantic

from pydantic import BaseModel

class student(BaseModel):
    name:str
    age:int
    gpa:float

s1=student(name='Ram',age=21,gpa=2.9)
print(s1)


print('-'*20)
#s2=student(name=99,age='twenty',gpa='excellent')
#print(s2)


"""(.venv) PS C:\GitHub> uv run .\fastapi\pyadantic_session1.py
99  twenty  False
--------------------
name='Ram' age=21 gpa=2.9
--------------------
Traceback (most recent call last):
  File "C:\GitHub\fastapi\pyadantic_session1.py", line 27, in <module>
    s2=student(name=99,age='twenty',gpa='excellent')
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\GitHub\.venv\Lib\site-packages\pydantic\main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
pydantic_core._pydantic_core.ValidationError: 3 validation errors for student
name
  Input should be a valid string [type=string_type, input_value=99, input_type=int]
    For further information visit https://errors.pydantic.dev/2.14/v/string_type
age
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='twenty', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
gpa
  Input should be a valid number, unable to parse string as a number [type=float_parsing, input_value='excellent', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/float_parsing"""

print('-'*20)

# Real world approach in api data will arrives in directory format.

raw_data={
    'name':'shyam',
    'age':20,
    'gpa':3.5
}

s2=student(**raw_data)
print(s2)

print('-'*20)

raw_data1={
    'name':'shyam',
    'age':'21',
    'gpa':'21.5'

}

s3=student(**raw_data1)
print(s3)
print(type(s3.name),type(s3.age),type(s3.gpa))


print('-'*20)

raw_data2={
    'name':'sham',
    'age':12.5,
    'gpa':'21.5'

}


#s3=student(**raw_data2)
#print(s3)
"""raceback (most recent call last):
  File "C:\GitHub\fastapi\pyadantic_session1.py", line 91, in <module>
    s3=student(**raw_data2)
       ^^^^^^^^^^^^^^^^^^^^
  File "C:\GitHub\.venv\Lib\site-packages\pydantic\main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
pydantic_core._pydantic_core.ValidationError: 1 validation error for student
age
  Input should be a valid integer, got a number with a fractional part [type=int_from_float, input_value=12.5, input_type=float]
    For further information visit https://errors.pydantic.dev/2.14/v/int_from_float"""
#print(type(s3.name),type(s3.age),type(s3.gpa))

print('-'*20)

# validationError

from pydantic import ValidationError

raw_data4={
    'name':1234,
    'age':'twenty'

}
try :
   s4 = student(**raw_data4)
except ValidationError as e:
    print(f'Total number of error found :{e.error_count()}')
    for err in e.errors():
        print(f"fields :{err['loc']},Type:{err['type']},message:{err['msg']}")


print('-'*20)

 # question for the 


from pydantic import BaseModel,ValidationError

class product(BaseModel):
    product_id :int
    name:str
    price: float
    in_stock:bool

try:
   product(product_id='50',price='199.99',in_stock='1')
except ValidationError as e:
    print(f'Total number of error found :{e.error_count()}')
    for err in e.errors():
            print(f"fields :{err['loc']},Type:{err['type']},message:{err['msg']}")


print('-'*20)
from pydantic import BaseModel,ValidationError

class product(BaseModel):
    product_id:int 
    name:str

# rquired and Non-nullable
# what happens when value is not provided in dict

value={
  'product_id':'50'
}

try:
    p1=product(**value)
except ValidationError as e:
    print(f'Total number of error: {e.error_count()}')
    for err in e.errors():
        print(f"fields :{err['loc']},Type:{err['type']},message:{err['msg']}")


print('-'*20)
# rquired and Non-nullable
# what happens if value is None 



value={
  'product_id':'50',
  'name': None

}

try:
    p1=product(**value)
except ValidationError as e:
    print(f'Total number of error: {e.error_count()}')
    for err in e.errors():
        print(f"fields :{err['loc']},Type:{err['type']},message:{err['msg']}")


print('-'*20)
from pydantic import BaseModel,ValidationError

class product(BaseModel):
    product_id:int 
    name:str | None

# rquired and nullable
# what happens when value is not provided in dict

value={
  'product_id':'50'
}

try:
    p1=product(**value)
except ValidationError as e:
    print(f'Total number of error: {e.error_count()}')
    for err in e.errors():
        print(f"fields :{err['loc']},Type:{err['type']},message:{err['msg']}")


print('-'*20)
# rquired and nullable
# what happens if value is None 



value={
  'product_id':'50',
  'name': None

}

try:
    p1=product(**value)
    print(p1)
except ValidationError as e:
    print(f'Total number of error: {e.error_count()}')
    for err in e.errors():
        print(f"fields :{err['loc']},Type:{err['type']},message:{err['msg']}")


