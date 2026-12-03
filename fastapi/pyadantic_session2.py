print('-'*20)
from pydantic import BaseModel,ValidationError

class product(BaseModel):
    product_id:int 
    name:str ='Ram'

# optional and non-nullable
# what happens when value is not provided in dict

value={
  'product_id':'50'
}

try:
    p1=product(**value)
    print(p1)
except ValidationError as e:
    print(f'Total number of error: {e.error_count()}')
    for err in e.errors():
        print(f"fields :{err['loc']},Type:{err['type']},message:{err['msg']}")


print('-'*20)
# optional and non_nullable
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



print('-'*20)
from pydantic import BaseModel,ValidationError

class product(BaseModel):
    product_id:int 
    name:str  | None =None

# optional and nullable
# what happens when value is not provided in dict

value={
  'product_id':'50'
}

try:
    p1=product(**value)
    print(p1)
except ValidationError as e:
    print(f'Total number of error: {e.error_count()}')
    for err in e.errors():
        print(f"fields :{err['loc']},Type:{err['type']},message:{err['msg']}")


print('-'*20)
# pydantic does not validte dafalut value by  itself
class Product(BaseModel):
    product_id:int='abc'

p=Product()
print(p)

print('-'*20)
from datetime import datetime,UTC
import time
class BadExample(BaseModel):
    created_dt:datetime=datetime.now(UTC)
b1=BadExample()
b2=BadExample()

print(b1)
time.sleep(2)
print(b2)
print(b1.created_dt==b2.created_dt)
# always True

print('-'*20)
#correct example
from uuid import UUID,uuid4
from pydantic import BaseModel,Field
import time
class GoodExample(BaseModel):
    request_id: UUID = Field(default_factory=uuid4)

    created_at:datetime=Field(default_factory=lambda :datetime.now(UTC))

g1=GoodExample()
time.sleep(2)
g2=GoodExample()

print(g1)
print(g2)
print(g1.created_at==g2.created_at)# always false

print('-'*20)
from datetime import datetime,UTC
from uuid import UUID ,uuid4
from pydantic import BaseModel,Field

class LLMChatRequest(BaseModel):
    #required
    prompt:str

    # optional with sensible production defaults
    model:str ='gpt-40-mini'
    temperature:float=0.7
    max_tokens :int |None=None 
    # None = let provider use model default
    system_prompt:str |None= None 
    # Optional system instrution
    stop_sequences:list[str]=Field(default_factory=list)

    # auto-generatd metadata per request

    trace_id:UUID=Field(default_factory=uuid4)
    created_at:datetime=Field(default_factory=lambda:datetime.now(UTC))

req =LLMChatRequest(prompt='Explain Rag in 2 secentences')
print(req)


req.stop_sequences.append('hello stop')
print(req)

print('-'*50)
class prompt(BaseModel):
    text :str =Field(description='User text value')
    user_id:str=Field(...,description='Caller user_id')
    value :str | None =Field(default=None ,description='random value')

print(prompt(text='abc',user_id='pqr',value=None))

print('-'*50)

# How to validate deafult value

class validateVal(BaseModel):
    product_id: int =Field(default='xyz',validate_default=True)

try:
    validateVal()
except ValidationError as e:
    print(e.errors()[0]['msg'])


print('-'*50)
# Dynamic Data assign

class ModeData(BaseModel):
    model_name:str
    version :int=1
    attribute_val:str = Field(default_factory=lambda data :f'{data['model_name']}:{data['version']}')

a= ModeData(model_name='gpt')
print(a)

print()
# questions for students
from uuid import UUID ,uuid4
from pydantic import BaseModel,ValidationError ,Field

class ExperimentRun(BaseModel):
    Experiment_name : str
    parent_run_id :str | None = None
    learning_rate :float = 0.001
    run_id :UUID =Field(default_factory=uuid4)
    metrices :dict[str,float] =Field(default_factory=dict)

e=ExperimentRun(Experiment_name='xyz',matrices={'abc':2.5})
e1=ExperimentRun(Experiment_name='abc',matrices={'pqr':5.5})

print(e)
print(e1)
print(e.run_id != e1.run_id)