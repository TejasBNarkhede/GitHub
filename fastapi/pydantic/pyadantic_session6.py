from pydantic import BaseModel,Field,ValidationError
from uuid import UUID,uuid4
from datetime import datetime,UTC
class baserecored(BaseModel):
    id :UUID =Field(default_factory=uuid4)
    created_at:datetime=Field(default_factory=lambda:datetime.now(UTC))
    status :str ='Active'

class Dataset(baserecored):
    name:str
    rows:int
    status:str='ready'

class Trainmodel(baserecored):
    model_name:str
    accuracy:float

ds=Dataset(name='trainingdata.csv',rows=500000)
tm=Trainmodel(model_name='gpt',accuracy=0.90)

print(ds)
print(tm)


print('-'*50) 
from typing import TypeVar,Generic

T=TypeVar('T')

class simplestudent(BaseModel):
    name:str
    gpa:float

class response(BaseModel, Generic[T]):
    success :bool
    message:str
    data:T

r_stud=response[simplestudent](
    success=True,
    message='test message',
    data={'name':'ram','gpa':3.0}

)

print(f'Name :{r_stud.data.name}')
print(r_stud)

# invalid

try:
    response[simplestudent](
        success=True,
        message="Test message",
        data={
            'name':'Ram','gpa':'anc'
        }
    )
except ValidationError as e:
    for err in e.errors():
        print(f"location :err['loc'] | message: {err['msg']}")

print('-'*25) 
class product(BaseModel):
    p_name:str
    price:int

p=response[product](
    success=True,
    message="laptop sale",
    data={'p_name' :'laptop','price':212}
)

print(p)

print('-'*25)

class batchresult(BaseModel,Generic[T]):
    total:int
    items:list[T]

class predict(BaseModel):
    label:str
    score:float

b=batchresult[predict](
    total=2,
    items=[{'label':'junk','score':0.90},{'label':'spam','score':0.93},]
)

print(b)
print('-'*25)
print(b.items[0].label)
print(type(b.items[0]))

print('-'*25)

InputT= TypeVar('InputT')
OutputT=TypeVar('OutputT')


class evalrecord(BaseModel,Generic[InputT,OutputT]):
    input_data:InputT
    output_data:OutputT


class prompt(BaseModel):
    text:str

class Answer(BaseModel):
    response:str
    confidence:float

ev =evalrecord[prompt,Answer](
    input_data={'text':'hi'},
    output_data={'response':'hello..','confidence':0.99}
)

print(ev)


print('-'*25)
try:
    class testdemo(BaseModel):
        title:str
        subtask :list[testdemo]=Field(default_factory=list)
except NameError as e:
    print(e)

print('-'*25)
#Pydantic Self-Referencing Models
class Agenttask(BaseModel):
    title:str
    completed:bool =False
    subtask:list['Agenttask']=Field(default_factory=list)

Agenttask.model_rebuild()

p1=Agenttask(title='Build Resume',subtask=[{'title':'Extract information','completed':True},{'title':'eduction score','subtask':[{'title':'school'},{'title':'certificates'}]}])

print(p1)
print(p1.title)

print('-'*25)

# mutual recursion
class author(BaseModel):
    name:str
    books:list['Book']=Field(default_factory=list)

class Book(BaseModel):
    title:str
    co_authors:list['author']=Field(default_factory=list)

author.model_rebuild()
Book.model_rebuild()

a=author(name='Ram',books=[{'title':'AI','co_authors':[{'name':'shyam'}]}])

print(a)