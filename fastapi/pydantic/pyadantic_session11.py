from pydantic import BaseModel,ValidationError,validate_call,Field,ConfigDict,SecretStr
from typing import Annotated
from pydantic_settings import BaseSettings  ,SettingsConfigDict

import json
# @validate_call
#
# before version
def print_no_of_books(name:str,cnt:int)->str:
    return f'{name} has {cnt} books.'

print(print_no_of_books('ram','five'))

print('-'*20)
# after version
@validate_call
def print_no_of_books(name:str,cnt:int)->str:
    return f'{name}has {cnt} books.'


try:
    print(print_no_of_books('ram','five'))
except ValidationError as e:
    print(e.errors()[0]['loc']," ",e.errors()[0]['msg']) 


print('-'*20)
@validate_call
def print_books(
    name: Annotated[str, Field(min_length=2)],
    cnt: Annotated[int, Field(ge=1)]
) -> str:
    return f"{name} has {cnt} books"

print(print_books('Ram', 1))

# try negative seniroe

print('-'*20)
try:
    print_books('R',1)
except ValidationError as e:
    print(e.errors()[0]['loc']," ",e.errors()[0]['msg']) 
    
    


print('-'*20)

# validate_return false | configdict

@validate_call(validate_return=True,config=ConfigDict(strict=True))
def sum_numbers(a:int ,b:int) -> int :
    return a+b

print(sum_numbers(1,2))
print('-'*20)

try:
    print(sum_numbers('2',10))
except ValidationError as e:
    print(e.errors()[0]['loc']," ",e.errors()[0]['msg']) 
    
print('-'*20)   


#pydantic setting
# model_name=gpt
# model_key=asdik

# dev  devepolmetn envromnet
# reiew enviroment
# production enviroment

# staging enviromnet-dev, QA,uat
# production envromnet -GO live

import os 
os.environ['port']='8000'
os.environ['model_name']='gpt'
os.environ['api_key']='jskefin-sdfef'

model_port=os.getenv('PORT')
print(model_port)

print('-'*20) 
class simplesetting(BaseSettings):
    port:int
    model_name: str
    api_key:str

s=simplesetting()
print(s)

# .env file uses
print('-'*20) 
#C:\GitHub\fastapi\.env


class setting(BaseSettings):
    model_config=SettingsConfigDict(env_file=r'C:\GitHub\fastapi\.env',env_file_encoding='utf-8',extra='ignore')
    port :int=3000
    api_key:SecretStr
     

print(setting( ))



print('-'*20)
# try how can you change env configuration value on the fly

class Settings(BaseSettings):
    app_name: str = "My Application"
    debug: bool = False


settings = Settings()

print(settings.app_name)
print(settings.debug)

# Change environment variables dynamically
os.environ["APP_NAME"] = "FastAPI Application"
os.environ["DEBUG"] = "True"

# Create a new Settings instance
settings = Settings()
print(settings)
settings.app_name='tejas'
print(settings)
print(settings.app_name)
print(settings.debug)

print('-'*20)
# enviroment specofic configuration

'''
#  enviroment specific
DEV_API_KEY
PROD_API_KEY


DEV_LLM__API_KEY

DEV_DB__API_KEY


'''

class LLLSub(BaseModel): 
    model: str
    temperature: float = 0.4


class prefixsettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix='DEV_',
        env_nested_delimiter='__',
        extra='ignore'
    )

    api_key: SecretStr
    llm: LLLSub


os.environ['DEV_API_KEY'] = 'secret-123'
os.environ['DEV_LLM__MODEL'] = 'gpt'

print(prefixsettings())


##model json scehma()
# field (description=creat)

print('-'*20)
class LLMexport(BaseModel):
    topic :str =Field(description='main topic of model')
    temperatuer:float =Field(ge=0.0,le=1.0,description='model temperctuere setting')
    tags:list[str]=Field(default_factory=True,description='required tags')

print(LLMexport.model_json_schema())

print('-'*20)

print(json.dumps(LLMexport.model_json_schema(),indent=2)) 