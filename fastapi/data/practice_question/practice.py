students = [
    {"name": "  ram patil  ", "score": 82},
    {"name": "SHYAM JOSHI ", "score": 45},
    {"name": "  geeta rao", "score": 91},
    {"name": "arjun ", "score": 59},
]

#"""Using a list comprehension (or dictionary comprehension inside a list comprehension), 
# build passed_students containing only students with score >= 60, 
# where each "name" is stripped of extra whitespace and converted to Title Case ("Ram Patil").

#Write a function average_score(records: list[dict]) -> float that returns the average score of
#  a list of records, and safely handles an empty list [] using try / except ZeroDivisionError (returning 0.0).

#Print passed_students, average_score(passed_students), and average_score([])."""



print("-"*15)
passed_students=[{"name":s["name"].strip().title(),"score":s["score"] }for s in students if s["score"] >=60]


def avg_score(records: list[dict]) -> float :
    try:
        total=sum(student['score']for student  in records)
        return  total/len(records)
    except ZeroDivisionError:
        return 0.0

print(passed_students)
print("-"*15)
print(avg_score(passed_students))

"""Q2. OOP Bank Account with Guardrails (Easy — 7 Points)
Build a plain Python class BankAccount (no Pydantic yet):

Requirements:

__init__(self, owner: str, balance: float = 0.0) stores owner and balance. Raise ValueError if the initial balance < 0.
deposit(self, amount: float) -> float: adds amount to balance and returns the new balance. Raise ValueError if amount <= 0.
withdraw(self, amount: float) -> float: subtracts amount from balance and returns the new balance. Raise ValueError if amount <= 0 or if amount > self.balance ("Insufficient funds").
__str__(self) -> str: returns a clean readable summary like "BankAccount(owner='Ram', balance=1500.00)".
Verification Checks:

Create an account for "Ram" with 1000.0, deposit 500.0, withdraw 300.0, and print the account.
Prove via try / except ValueError that withdrawing 5000.0 and depositing -100.0 both raise ValueError."""

class InsufficientBalanceError(Exception):
    pass

class BankAccount:
    def __init__(self,owner : str,balance : float = 0.0):
        self.owner = owner
        if balance < 0:
            raise ValueError("Initial balance is zero")
        self.balance = balance

    def __str__(self)->str:
        return f"BankAccount(owner = {self.owner},balance = {self.balance})"

    def deposite(self, amount : float) -> float:
        if amount <= 0:
            raise ValueError("amount must be gt 0")
        else:
            self.balance += amount
            return self.balance

    def withdrawl(self,amount : float) -> float:
        if amount <= 0:
            raise ValueError("amount must be gt 0")
        elif amount > self.balance:
            raise InsufficientBalanceError("amount must be less than balance ")
        else:
            self.balance -= amount
            return self.balance

#verification check:
try:
    v1=BankAccount(owner="Ram",balance=199.60)
    print(v1.deposite(500.0))
    print(v1.withdrawl(300.0))


    # print(v1.deposite(-100.0))
    # print(v1.withdrawl(5000.0))

except ValueError as e:
    print(e)
except InsufficientBalanceError as e:
    print(e)

"""Q3. OOP Inheritance & Polymorphism (BaseProcessor) (Medium — 7 Points)
You are building a lightweight text preprocessing pipeline in pure Python OOP:

Requirements:

Create a parent class BaseProcessor:
__init__(self, name: str) stores self.name.
process(self, text: str) raises NotImplementedError("Subclasses must implement process()").
Create child class TextCleaner(BaseProcessor) that overrides process(self, text: str) -> str to strip leading/trailing spaces and convert the text to lowercase.
Create child class WordCounter(BaseProcessor) that overrides process(self, text: str) -> int to return the number of words in the cleaned text.
Put instances of both subclasses into a processors list, loop over them on "   Hello AI Engineers   ", and print f"{p.name} -> {p.process(sample)}"."""

class Baseprocessor():
    def __init__(self,name:str):
        self.name = name

    def process(self,text: str):
        raise NotImplementedError("subclasses must implement process()")

class Textcleaner(Baseprocessor):
    def process(self, text : str)->str:
        return text.strip().lower()

class Wordcounter(Baseprocessor):
    def process(self, text: str)-> int:
        return len(text.split())

try:
    listt=[Textcleaner('Cleaner'),Wordcounter('Counter')]
    textt ="    hello ai engg   "

    for i in listt:
        print(f"{i.name} --> {i.process(textt)}")

except NotImplementedError as e:
    print(e)

"""
Q4. Type-Annotated Functions, Literal, & StrEnum (Easy — 8 Points)
Write clean Python type hints (no Pydantic yet) for the following:
Requirements:
Define a StrEnum named LogLevel with INFO = "info", WARNING = "warning", ERROR = "error".
Write a function format_metric(name: ..., value: ..., unit: ... = None) -> str:
name is a str
value can be an int or float
unit is optional (str | None = None)
Returns "accuracy = 0.94" (when unit is None) or "latency = 120 ms" (when unit="ms").
Write a function log_alert(message: str, priority: Literal["low", "medium", "high"], level: LogLevel = LogLevel.INFO) -> str that returns a formatted alert string.
Write a function count_labels(labels: list[str]) -> dict[str, int] that returns a frequency dictionary of each label.
Runtime Proof: Demonstrate in 2 lines why plain Python type hints are passive (e.g., passing "not_a_number" or "critical" still executes without raising a runtime TypeError)."""



from enum import StrEnum
from typing import Literal


class loglevel(StrEnum):
    Info="info"
    WARNING = "warning"
    ERROR = "error"

def format_metric(name:str,value: int | float,unit: str |None=None) -> str :
    if unit is None:
        return  f'name = {value} '
    return f'name  ={value} {unit} '


def log_alert(message :str ,priority :Literal["low", "medium", "high"],level:loglevel.Info)->str:
    return f'[{level.value.upper()}][{priority.upper()}]{message}'


def count_lebels(lebels :list[str])->dict[str,int]:
    frequency={}

    for label in lebels:
        frequency[label]=frequency.get(label,0)+1

        return frequency

print("-"*15)

print(format_metric("accuracy", 0.94))

print(format_metric("latency", 120, "ms"))


print(log_alert("Server is running slowly", "high", loglevel.WARNING))

print("-"*15)
print(count_lebels(["Python", "Java", "Python", "FastAPI", "Java", "Python"]))
print("-"*15)
print(format_metric("accuracy", "not_a_number"))
print("-"*15)
print(log_alert("Something happened", "critical" ,loglevel.Info))

"""
Q5. Product Model, Lax Coercion, & Multi-Error Inspection (Easy — 8 Points — Step 1)
Create a Pydantic BaseModel named Product with fields:

product_id: int
name: str
price: float
in_stock: bool
Tasks:

Valid Coerced Path: Validate {"product_id": "50", "name": "Mechanical Keyboard", "price": "199.99", "in_stock": "yes"}, print the model, and print type(...) for all 4 attributes to prove coercion happened.
Broken Input Path (All-at-Once Errors): Inside try / except ValidationError as e:, test an invalid payload with at least 3 simultaneous errors (for example: product_id=12.7 [lossy float], name=101 [int passed to str in v2], and missing price). Print e.error_count() and loop over e.errors() printing err["loc"], err["type"], and err["msg"].

"""
print("-"*15)
from pydantic import BaseModel,ValidationError
class product(BaseModel):
    
        product_id: int
        name: str
        price: float
        in_stock: bool

v={"product_id": "50", "name": "Mechanical Keyboard", "price": "199.99", "in_stock": "yes"}
p=product.model_validate(v)
print(p)
print("-"*15)
s={"product_id": 12.7, "name": 101, }
try:
   product.model_validate(s)
except ValidationError as e :
    print(e.error_count())
    for err in e.errors():
        print(err["loc"],'-->', err["type"],'-->',err["msg"])

"""Q6. Required vs. Nullable vs. Optional, default_factory, & model_fields_set (Medium — 9 Points — Step 2)
Create an ML experiment tracking model ExperimentLog(BaseModel) with exact field rules:

run_id: auto-generated fresh UUID for every instance (Field(default_factory=...))
created_at: auto-generated fresh UTC datetime for every instance (Field(default_factory=...))
experiment_name: required, non-nullable str
parent_run_id: required key, nullable (str | None)
learning_rate: optional, non-nullable float defaulting to 0.001
notes: optional, nullable str | None = None
tags: fresh empty list[str] by default (Field(default_factory=list))
Tasks:

Create two separate instances:
log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)
log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")
Assert/prove log1.run_id != log2.run_id and log1.tags is not log2.tags.
Print log1.model_fields_set and log2.model_fields_set — notice which fields appear and which defaults do not.
Test inside try / except ValidationError: omitting parent_run_id completely fails, and passing learning_rate=None fails."""

print("-"*15)
from uuid import UUID,uuid4
from datetime import datetime,UTC
from pydantic import BaseModel,ValidationError,Field
class ExperimentLog(BaseModel):
    run_id: UUID =Field(default_factory=uuid4)
    created_at: datetime=Field(default_factory=lambda:datetime.now(UTC))
    experiment_name:str 
    parent_run_id:str|None
    learning_rate:float=0.001
    notes:str|None=None
    tags:list[str] =Field(default_factory=list)

log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)
log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")

print(log1)
print("-"*15)
print(log2)
print("-"*15)
print(log1.run_id != log2.run_id )
print(log1.tags is not log2.tags )
print("-"*15)
print(log1.model_fields_set)
print(log2.model_fields_set)

print("-"*15)
# invalid parent_run_id
try:
    log3 = ExperimentLog(experiment_name="baseline_v1")

except ValidationError as e:
    print(e)

print("-"*15)
# invalid parent_run_id  is none and learning rate is none
try:
    log3 = ExperimentLog(experiment_name="baseline_v2",parent_run_id=None,learning_rate=None)

except ValidationError as e:
    print(e)

""". Numeric Constraints, Boundaries, & Blocking NaN/inf (Medium — 9 Points — Step 3)
Create MLTrainingConfig(BaseModel) with:

epochs: int strictly >= 1 and <= 500
batch_size: int strictly > 0, <= 256, and a multiple of 8 (default 32)
learning_rate: float strictly > 0.0 and < 1.0, blocking NaN and inf (allow_inf_nan=False)
dropout: float >= 0.0 and <= 0.5, blocking NaN and inf (default 0.1)
Tasks:

Verify boundary case epochs=1, learning_rate=0.001, dropout=0.0 passes.
Inside separate try / except ValidationError blocks (or a loop over bad cases), verify all 4 invalid inputs fail:
epochs=0
batch_size=15 (not a multiple of 8)
learning_rate=float("nan")
dropout=float("inf")"""


print("-"*15)
from pydantic import BaseModel,ValidationError,Field
class MLTrainingConfig(BaseModel):
    epochs: int =Field(ge=1, le=500)
    batch_size:int=Field(gt=0,le=256,multiple_of=8,default=32)
    learning_rate:float =Field(gt=0.0, lt=1.0 ,allow_inf_nan=False)
    dropout: float =Field(ge=0.0,le=0.5,allow_inf_nan=False,default=0.1)
print("-"*15)
m=MLTrainingConfig(epochs=12,learning_rate=0.001,dropout=0.0)
print(m)
#  Invalid case 1: epochs = 0
print("-"*15)
try:
    MLTrainingConfig(epochs=0,learning_rate=0.001)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])
#  Invalid case 2: batch_size = 15
print("-"*15)
try:
    MLTrainingConfig(epochs=10,batch_size=15,learning_rate=0.001)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

#  Invalid case 3: learning_rate = NaN
print("-"*15)
try:
    MLTrainingConfig(epochs=10,learning_rate=float("nan"))
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])

#  Invalid case 4: dropout = inf
print("-"*15)
try:
    MLTrainingConfig(epochs=10,learning_rate=0.001,dropout=float("inf"))
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],'-->',err['msg'])


"""Q8. Reusable Annotated Types, StringConstraints, & List Element Bounds (Industry-Ready — 10 Points — Step 3)
You are building a grading & embedding submission validator.

Tasks:

Define 3 reusable Annotated custom types:
CleanName: stripped non-empty string with min_length=2 using StringConstraints.
CourseCode: stripped, auto-uppercased string matching 2–4 letters, a hyphen, and 3 digits (e.g., " ai-101 " → "AI-101"). (Remember the StringConstraints execution order when writing your pattern!)
Probability: float between 0.0 and 1.0 inclusive, with allow_inf_nan=False.
Create EvalSubmission(BaseModel) using those custom types:
student_name: CleanName
course_code: CourseCode
scores: list[Probability] = Field(min_length=1, max_length=5)
embedding: list[float] = Field(min_length=3, max_length=3, repr=False)
Valid Check: Create a submission with student_name="  ram patil  ", course_code="  ml-204 ", scores=[0.85, 0.92], embedding=[0.1, -0.4, 0.7]. Print the object and verify course_code == "ML-204" and embedding is hidden from print().
Negative Checks: Test via try / except ValidationError that:
student_name="   " (whitespace-only) is rejected.
scores=[0.8, 1.25] (element inside list > 1.0) is rejected, and print err["loc"] to show the exact failing list index."""

print("-"*15)
from typing import Annotated
from pydantic import BaseModel,ValidationError,StringConstraints

CleanName = Annotated[str, StringConstraints(strip_whitespace= True , min_length=2)]
CourseCode = Annotated[str, StringConstraints(strip_whitespace=True,to_upper=True, pattern=r"^[aA-Za-z]{2,5}-\d{3}$")]
Probability =  Annotated[float,Field(gt=0.0,lt=1.0,allow_inf_nan=False)]

class EvalSubmission(BaseModel):
    student_name: CleanName
    course_code: CourseCode
    scores: list[Probability]= Field(min_length=1, max_length=5)
    embedding: list[float] = Field(min_length=3, max_length=3, repr=False)

print("-"*15)
e = EvalSubmission(
    student_name="  ram patil   ",
    course_code="  ml-204 ",
    scores=[0.85, 0.92],
     embedding=[0.1, -0.4, 0.7]
    )
print(e)

# invalid case 1 : whitespace only rejected
print("-"*15)
try:
    e = EvalSubmission(
    student_name="    ",
    course_code="  ml-204 ",
    scores=[0.85, 0.92],
     embedding=[0.1, -0.4, 0.7]
    )
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
            print(err['loc'],'-->',err['msg'])

# invalid case 2 :(element inside list > 1.0) is rejected
print("-"*15)
try:
    e = EvalSubmission(
    student_name=" ram patil   ",
    course_code="  ml-204 ",
    scores=[0.8, 1.25],
     embedding=[0.1, -0.4, 0.7]
    )
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
            print(err['loc'],'-->',err['msg'])

"""Q9. Controlled Vocabularies, Dates & Timezones (Medium — 9 Points — Step 4)
Create StudentEnrollment(BaseModel) with:

enrollment_id: UUID
student_name: str
dob: PastDate
department: Department — a StrEnum with CS = "Computer Science", AI = "Artificial Intelligence", DS = "Data Science"
study_mode: Literal["online", "offline", "hybrid"]
enrolled_at: AwareDatetime
Tasks:

Validate a valid record using raw JSON-style strings:
enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8"
dob="2001-08-15"
department="Artificial Intelligence"
study_mode="hybrid"
enrolled_at="2026-12-05T10:30:00+05:30"
Print type(enrollment_id), type(dob), and check department == "Artificial Intelligence".
Inside try / except ValidationError, verify that all 3 fail together: future dob="2099-01-01", invalid study_mode="weekend", and naive enrolled_at="2026-12-05T10:30:00" (missing timezone)."""
print("-"*15)
from uuid import UUID,uuid4
from enum import StrEnum
from pydantic import BaseModel,ValidationError,PastDate,AwareDatetime
class Department(StrEnum):
    CS="Computer Science"
    AI = "Artificial Intelligence"
    DS = "Data Science"
class StudentEnrollment(BaseModel):
    enrollment_id: UUID
    student_name: str
    dob:PastDate
    department:Department
    study_mode: Literal["online", "offline", "hybrid"]
    enrolled_at: AwareDatetime

r_json = '''{
    "enrollment_id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
    "student_name" :"Tejas Narkhede",
    "dob": "2001-08-15",
    "department": "Artificial Intelligence",
    "study_mode": "hybrid",
    "enrolled_at": "2026-11-12T18:00:00+05:30"
}'''
print("-"*15)
s=StudentEnrollment.model_validate_json(r_json)
print(s)

enrollment_id=s.enrollment_id
dob=s.dob
department=s.department
print("-"*15)
print(type(enrollment_id))
print(type(dob))
print(department=='Artificial Intelligence')
print("-"*15)
invalid_data='''{
    "enrollment_id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
    "student_name" :"Tejas Narkhede",
    "dob": "2099-01-01",
    "department": "Artificial Intelligence",
    "study_mode": "weekend",
    "enrolled_at": "2026-12-05T10:30:00"
}'''
# invlaid case 
try:
    s=StudentEnrollment.model_validate_json(invalid_data)
except ValidationError as e:
      print(e.error_count())
      for err in e.errors():
                print(err['loc'],'-->',err['msg'])

"""Q10. SecretStr, HttpUrl, ByteSize, & Json[T] (Medium — 9 Points — Step 4)
Create AIProviderConfig(BaseModel) with:

endpoint: HttpUrl
api_key: SecretStr
max_memory: ByteSize
model_params: Json[dict[str, float]]
Tasks:

Instantiate AIProviderConfig with:
endpoint="https://api.example.com/v1/generate"
api_key="sk-prod-very-secret-9876"
max_memory="8GB"
model_params='{"temperature": 0.2, "top_p": 0.95}'
Print the config object and confirm api_key is masked (**********).
Print cfg.api_key.get_secret_value(), str(cfg.endpoint), cfg.max_memory.human_readable(), and type(cfg.model_params) (dict).
Inside try / except ValidationError, verify invalid endpoint="not-a-url" and invalid JSON string model_params="{bad json}" are rejected."""

print("-"*15)
from pydantic import BaseModel,ValidationError,HttpUrl,SecretStr,ByteSize,Json
class AIProviderConfig(BaseModel):
    endpoint:HttpUrl
    api_key:SecretStr
    max_memory:ByteSize
    model_params:Json[dict[str,float]]

a=AIProviderConfig(endpoint="https://api.example.com/v1/generate",api_key="sk-prod-very-secret-9876",max_memory="8GB",model_params='{"temperature": 0.2, "top_p": 0.95}')
print(a)
print("-"*15)
print(a.api_key.get_secret_value())
print(a.endpoint)
print(a.max_memory.human_readable())
print(type(a.model_params))
print("-"*15)
# invalid case
try:
    a=AIProviderConfig(endpoint="not-a-url",api_key="sk-prod-very-secret-9876",max_memory="8GB",model_params="{bad json}")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                    print(err['loc'],'-->',err['msg'])

"""Q11. Serialization, Enum vs. StrEnum in model_dump(), & Export Filters (Industry-Ready — 9 Points — Step 5)
A teammate asks why json.dumps(model.model_dump()) crashes on one Enum model but succeeds on another. Build a model to prove and control all export behaviors:

Tasks:

Define:
Plain class PlanEnum(Enum): FREE = "free"; PRO = "pro"
class RoleStrEnum(StrEnum): STUDENT = "student"; MENTOR = "mentor"
class UserAccount(BaseModel) with id: UUID, name: str, plan: PlanEnum, role: RoleStrEnum, bio: str | None = None, country: str = "India".
Instantiate u = UserAccount(id="d15782d9-3d8f-4624-a88b-c8e836569df8", name="Ram", plan="pro", role="mentor", bio=None).
Prove & Print:
What u.model_dump() produces (notice plan and role remain Enum instances).
That json.dumps(u.model_dump()) fails with TypeError (catch it in try / except TypeError), whereas json.dumps(u.model_dump(mode="json")) succeeds.
What u.model_dump_json(indent=2) produces.
The difference between u.model_dump(exclude_none=True) and u.model_dump(exclude_unset=True) (notice what happens to bio vs. country!).
Also create a second tiny model PlainEnumUser(BaseModel) with model_config = ConfigDict(use_enum_values=True) and plan: PlanEnum to show model_dump() emitting "pro" directly as a str"""
print("-"*15)
import json
from enum import Enum,StrEnum
from pydantic import BaseModel, ValidationError,Json, ConfigDict
from uuid import UUID,uuid4
class planEnum(Enum):
    FREE="free"
    PRO="pro"

class RoleStrEnum(StrEnum):
     STUDENT="student"
     MENTOR="mentor"

class useraccount(BaseModel):
     id:UUID
     name: str
     plan:planEnum
     role:RoleStrEnum
     bio:str|None =None 
     country:str='India'

u=useraccount(id="d15782d9-3d8f-4624-a88b-c8e836569df8",name="Ram", plan="pro",role="mentor", bio=None)
print(u)
u1=u.model_dump()
print("-"*15)

print(type(u1['plan']))
print(type(u1['role']))
print("-"*15)
# invalid case json.dumps is fail
try:
    print(json.dumps(u.model_dump()))
except TypeError as e:
    print(e)   
print("-"*15)

# invalid 
print(json.dumps(u.model_dump(mode="json")))

print("-"*15)

print(u.model_dump_json(indent=2))
print("-"*15)

print(u.model_dump(exclude_none=True))
print("-"*15)
print(u.model_dump(exclude_unset=True))
print("-"*15)
class PlainEnumUser(BaseModel):
    model_config = ConfigDict(use_enum_values=True)
    plan: planEnum

p=PlainEnumUser(plan='pro')

print(p.model_dump())
print("-"*15)
print(type(p.model_dump()['plan']))

"""Q12. TypeAdapter on Raw JSON Arrays & In-Memory Python Lists (Industry-Ready — 9 Points — Step 5)
You are given this raw JSON array string representing 3 student records:

raw_students_json = """
[
    {
        "id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
        "name": "Eric Travis",
        "date_of_birth": "1995-05-25",
        "GPA": "3.0",
        "course": "Computer Science",
        "fees_paid": False
    },
    {
        "id": "4c7b4c43-c863-4855-abc0-3657c078ce23",
        "name": "Mark Smith",
        "date_of_birth": "1996-02-10",
        "GPA": "2.5",
        "course": 'Null',
        "fees_paid": False
    },
    {
        "id": "5cd9ad59-fcf1-462c-8863-282a9fb693e4",
        "name": "Marissa Barker",
        "date_of_birth": "1996-10-01",
        "GPA": "3.5",
        "course": "Biology",
        "fees_paid": False
    }
]
"""
Tasks:

Create a StudentRecord(BaseModel) matching all 6 fields (id: UUID, name: str, date_of_birth: date, GPA: float with ge=0.0, le=4.0, course: str | None = None, fees_paid: bool).
Create adapter = TypeAdapter(list[StudentRecord]) once, and parse raw_students_json using adapter.validate_json(raw_students_json).

Verify len(students) == 3 and print each student's name and GPA.

Export "Mark Smith" (whose course is None) using model_dump(mode="json", exclude_none=True) and verify "course" is removed from the dictionary.

Export the entire students list back into a formatted JSON string using adapter.dump_json(students, indent=2).decode().

In-Memory Python List Check: Pass a Python list[dict] (not a JSON string!) with 1 valid student and 1 invalid student (GPA=4.8) to adapter.

validate_python(...) inside try / except ValidationError as e: and print the exact failing err["loc"] index."""
print("-"*15)
from datetime import date
from uuid import UUID,uuid4
from pathlib import Path
from pydantic import BaseModel,ValidationError,Field,TypeAdapter
class  StudentRecord(BaseModel):
     id :UUID
     name:str
     date_of_birth:date
     GPA:float =Field(ge=0.0,le=4.0)
     course:str|None=None
     fees_paid:bool

r=Path(r"C:\GitHub\fastapi\data\data.json").read_text()

adapter=TypeAdapter(list[StudentRecord])
raw_students_json=adapter.validate_json(r)
print("-"*15)
print(len(raw_students_json)==3)
print("-"*15)
for rr in  raw_students_json:
    print(f'{rr.name} ---> {rr.GPA}')

marks= StudentRecord(id= "4c7b4c43-c863-4855-abc0-3657c078ce23",
        name = "Mark Smith",
        date_of_birth = "1996-02-10",
        GPA = "2.5",
        course= None,
        fees_paid= True
)
print("-"*15)
m=marks.model_dump(mode="json", exclude_none=True)
print(m)

print("-"*15)
json_data = adapter.dump_json(r, indent=2).decode()
print(json_data)
print("-"*15)
stu_list = [
      {
    "id": "877e0f1c-1f58-4c2a-9a10-123456789003",
    "name": "Priya Sharma",
    "date_of_birth": "2003-02-10",
    "GPA": 3.8,
    "course": "B.Sc",
    "department": "Data Science",
    "fees_paid": False
  },

  {
    "id": "877e0f1c-1f58-4c2a-9a10-123456789005",
    "name": "Sneha Patil",
    "date_of_birth": "2001-06-12",
    "GPA": 4.8,
    "course": "MCA",
    "department": "Computer Science",
    "fees_paid": True
  }
]

try:
    adapter.validate_python(stu_list)
except ValidationError as e:
    print(f'Total no of errors found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']}")