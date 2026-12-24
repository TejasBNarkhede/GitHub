
"""
# custome validators

1 input gate-check & clean messy or wrong data comming in 
2 output formater- format clearn data going out

5 stage in lifecycle

1 @model_validator(mode='before')
2 @field_validator(mode='before') $45.50
3 core type & field(...)
4 @field_validator(mode='after')
5 @model_validator(mode='after')

"""

# @model_valitor(mode='before')

from pydantic import BaseModel,field_validator,ValidationError
print('-'*30) 
class simplestudent(BaseModel):
    name:str

    @field_validator('name')
    @classmethod
    def clean_name(cls, v:str)->str:
        v=v.strip().title()
        if not  v:
            raise ValueError('name can not be empty')
        return v


s=simplestudent(name='ram patil')
print(s)

#invlaid serniro
try:
    simplestudent(name='')
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*30) 
# multifield validator
class companydata(BaseModel):
    name:str
    email:str

    @field_validator('name')
    @classmethod
    def clean_name(cls, v:str)->str:
            v=v.strip().title()
            if not  v:
                raise ValueError('name can not be empty')
            return v
    @field_validator('email')
    @classmethod
    def check_company_domain(cls, v:str)->str:
         v=v.strip().lower()
         if not v.endswith('company.com'):
              raise ValueError('must have company.com domain')

         return v

c=companydata(name=' ram patil ',email='abc@company.com')
print(c)


# invlaid secneior
try:
     companydata(name='ram ',email='abc@gmail.com')
except ValidationError as e:
     print(e.errors()[0]['msg'])


# forget about return v
print('-'*30)    
class companydata(BaseModel):
    name:str
    email:str

    @field_validator('name')
    @classmethod
    def clean_name(cls, v:str)->str:
            v=v.strip().title()
            if not  v:
                raise ValueError('name can not be empty')
            return v 



c=companydata(name=' ram patil ',email='abc@company.com')
print(c)


print('-'*30) 


# mode='before'
# mode='after'
# mode='wrap'

from typing import Any

# price ='$1,455.50'

class item(BaseModel):
    price:float

    @field_validator('price',mode='before')
    @classmethod
    def format_price(cls, v:Any)->Any:
                if isinstance(v,str):
                      v=v.replace("$","").replace(",","").strip()
                return v 

p=item(price='$1,455.00')    
print(p)


# mode wrap
class SafeStudent(BaseModel):
    age:int

    @field_validator('age',mode='wrap')
    @classmethod
    def safe_age(cls, v:Any,handler):
           
            print('1 . BEFORE handler:',repr(v))
            try:
                     result=handler(v)
            except ValidationError:
                     print('->> Handler failed ! using fallback 18')
                     return 18
            print('2 After handler :',result)
           
            return result
    

s=SafeStudent(age=21)
print(s)

s1=SafeStudent(age='unknown')
print(s1)