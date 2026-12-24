# validtion info
from pydantic import BaseModel,ValidationError,field_validator,Field,ValidationInfo,model_validator,BeforeValidator, AfterValidator
from typing import Any
print('-'*30)
class pricevalidate(BaseModel):
    min_price:float=Field(ge=0)
    max_price:float


    @field_validator('max_price')
    @classmethod
    def check_max_price(cls,v:float,info:ValidationInfo) ->float:
        print(info.data)
        if 'min_price' in info.data and v < info.data['min_price']:
            raise ValueError(f'{info.field_name} cannot be less than min_price...!')
        return v


print(pricevalidate(min_price='100',max_price='150'))


try:
    pricevalidate(min_price='100',max_price='50')

except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*30)

print('-'*30)
class pricevalidate(BaseModel):
   
    max_price:float=Field(le=1000)
    min_price:float


    @field_validator('min_price')
    @classmethod
    def check_max_price(cls,v:float,info:ValidationInfo) ->float:
        print(info.data)
        if 'max_price' in info.data and v > info.data['max_price']:
            raise ValueError(f'{info.field_name} cannot be less than min_price...!')
        return v


print(pricevalidate(min_price='100',max_price='150'))

print('-'*30)

# model validotor mode afterr
from datetime import datetime,date
from typing import Self,Annotated
class vacationdates(BaseModel):
    start:date
    end:date

    @model_validator(mode='after')
    def check_dates(self) ->Self:
        if self.end<self.start:
            raise ValueError('end date should be less than start date')
        return self


print(vacationdates(start='2026-12-25',end='2026-12-31'))

print('-'*30)


try:
    vacationdates(start='2026-12-25',end='2026-12-01')
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*30)

# model validotor (mode='before')

class LLMJOb(BaseModel):
    prompt:str


    @model_validator(mode='before')
    @classmethod
    def map_values(cls ,data:Any) ->Any:
        if isinstance(data, dict) and 'question' in data and 'prompt' not in data:
            return {**data,'prompt':data['question']}
        return data


print(LLMJOb(question='Explain fastapi'))
print('-'*30)


#reausable function validators
#beforevalidaotor and aftervalidator
 

def parse_currency(v:Any)->Any:
    return v.replace('$','').replace(',','').strip() if isinstance(v,str) else v

Rupeelidator=Annotated[
    float,
    BeforeValidator(parse_currency),
    AfterValidator(lambda x:round (x,2))

]
    

class invoice(BaseModel):
    total:Rupeelidator
    item:str

print(invoice(total='$1,234.504', item='laptop'))


print('-'*30)

# wrap validator

from datetime import date,datetime
from typing import Annotated,Any
from pydantic import BaseModel,ValidationError,WrapValidator,field_serializer,PlainSerializer,SecretStr,model_serializer,SerializationInfo



def parse_flex_date(v:Any,handler)->date:
    try:
        return handler(v)
    except ValidationError:
        if isinstance(v,str):
            return datetime.strptime(v.strip(),'%d/%m/%Y').date()
        raise


flexibledate = Annotated[
    date,
    WrapValidator(parse_flex_date)
]


class studentform(BaseModel):
    name: str
    exam_date: flexibledate

print(studentform(name='ram',exam_date='2026-12-20'))
print('-'*30)
print(studentform(name='shyam',exam_date='20/12/2026'))


#  seliazer
#@field_serialzer
print('-'*30)
class examscore(BaseModel):
    student:str
    mark:float

    @field_serializer('mark',when_used='json')
    def valid_json(self,v:float)->float:
        return round(v,2)


s=examscore(student='ram',mark='85.121523223')
print(s.model_dump())
print(s.model_dump(mode='json'))
print(s.model_dump_json())



print('-'*30)
# plain serilizer

formateddolar = Annotated[
    Rupeelidator,
    PlainSerializer(
        lambda v: f'${v:.2f}',
        when_used='json'
    )
]

class Bill(BaseModel):
    amount: formateddolar


b = Bill(amount='$1,245.1234')

print(b.model_dump())
print(b.model_dump(mode='json'))


print('-'*30)
#  wrap serilizer
class safeproviderconfig(BaseModel):
    provider:str
    api_key:SecretStr
    fallback:str | None=None

    @model_serializer(mode='wrap')
    def uppercase_in_json(self,handler,info:SerializationInfo)->dict:
        data=handler(self)
        if info.mode=='json' and 'provider' in data:
            data['provider']=data['provider'].upper()
        return data

cfg=safeproviderconfig(provider='openai',api_key='sk-secret')


print('python mode',cfg.model_dump(exclude={'api_key'},exclude_none=True))
print('-'*30)
print('json mode',cfg.model_dump(mode='json',exclude={'api_key'},exclude_none=True))

print('-'*30)

# invlaid do not used safe mode
class problemproviderconfig(BaseModel):
    provider:str
    api_key:SecretStr
    fallback:str | None=None


    @model_serializer
    def custom_func(self)->dict:
        return{'provider':self.provider,'api_key':self.api_key.get_secret_value(),'fallback':self.fallback}


ppc=problemproviderconfig(provider='GPT',api_key='adsfsdgdfgfdh')

print(ppc.model_dump(exclude={'api_key'},exclude_none=True))

print('-'*30)



# assignment
import re

from pydantic import BaseModel, SecretStr, field_validator, model_validator

class usersignup(BaseModel):

    username: str
    password: SecretStr
    confirm_password: SecretStr

    @field_validator('username', mode='after')
    @classmethod
    def validate(cls, v):

        if len(v) < 8:
            raise ValueError('username must contain at least 8 characters')

        if not re.search(r'\d', v):
            raise ValueError('username must contain at least one digit')

        return v

    @model_validator(mode='after')
    def check_passwords(self):

        if self.password != self.confirm_password:
            raise ValueError('passwords do not match')

        return self


u = usersignup(
    username='tejas1234',
    password='Tejas1234',
    confirm_password='Tejas1234'
)

print(u)



from typing import Annotated, Any
from pydantic import BaseModel, BeforeValidator

def clean_tags(v: Any) -> list[str]:

    if isinstance(v, str):
        v = v.split(',')

    if isinstance(v, list):
        v = [tag.strip().lower() for tag in v]

        v = list(dict.fromkeys(v))

        return v

    raise ValueError('Input must be a string or list')


CleanTagList = Annotated[
    list[str],
    BeforeValidator(clean_tags)
]


class Blog(BaseModel):
    tags: CleanTagList


b = Blog(tags='Python, Django, PYTHON,  Pandas, Django')

print(b)
print(b.tags)



# 3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.

from pydantic import BaseModel,ValidationError,field_serializer

class predictionLog(BaseModel):
    label : str
    confidence : float | None = None


    @field_serializer("confidence",when_used="json-unless-none")
    def roundd(self,s):
        return round(s,3)


v = predictionLog(label="gpt-4",confidence=1.33902)

print(v.model_dump())
print(v.model_dump(mode="json"))
print(v.model_dump_json())