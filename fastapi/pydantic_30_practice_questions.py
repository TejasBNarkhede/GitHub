

# ============================================================
# BASIC LEVEL — QUESTIONS 1 TO 10
# ============================================================

# Q1. Student Registration
# Create a Student model with:
#   name: str
#   age: int
#   marks: float
# Create one valid student object and print it.
# Then try passing age as "21" and observe whether Pydantic converts it.
# TODO: Write your code below.

from pydantic import BaseModel 
class student(BaseModel):
    name :str
    age:int
    marks:float

s=student(name='Tejas',age='21',marks=40.5)
print(s)
print(type(s.age))

# Q2. Strict Integer Validation
# Create a model named StrictEmployee.
# Add age: int using Field(strict=True).
# Test these inputs separately:
#   age=25
#   age="25"
# Catch and print ValidationError for the invalid input.
# TODO: Write your code below.
from pydantic import BaseModel,Field,ValidationError
class StrictEmployee(BaseModel):
    age: int =Field(strict=True)

s=StrictEmployee(age=25)
print(s)

try:
   s1=StrictEmployee(age='25')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'] ,'-->',err['msg'])





# Q3. Model-Wide Strict Mode
# Create a model named StrictProduct using ConfigDict(strict=True).
# Fields:
#   product_id: int
#   price: float
#   name: str
# Test one input with correct Python types and another with strings
# for product_id and price. Observe the validation results.
# TODO: Write your code below.

from pydantic import BaseModel,Field,ValidationError,ConfigDict
class StrictProduct(BaseModel):
    model_config=ConfigDict(strict=True)
    product_id:int
    price:float
    name:str

try:

   s=StrictProduct(product_id=10,price=25.2,name='abc')
   print(s)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'] ,'-->',err['msg'])


# Q4. Required Fields
# Create a Course model with:
#   course_id: int
#   course_name: str
# Try creating an object with only course_id.
# Catch ValidationError and print the number of errors and their details.
# TODO: Write your code below.
from pydantic import BaseModel,Field,ValidationError
class course(BaseModel):
    course_id:int
    course_name:str
try:
    c=course(course_id=10)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'] ,'-->',err['msg'])



# Q5. Nullable but Required
# Create a UserProfile model with:
#   user_id: int
#   middle_name: str | None
# Test:
#   a) middle_name is not supplied
#   b) middle_name=None
#   c) middle_name="Kumar"
# Explain in comments which cases are valid.
# TODO: Write your code below.

class UserProfile(BaseModel):
    user_id:int
    middle_name:str |None=None
print('-'*20)
#test 1
u=UserProfile(user_id=101)
print(u)
print('-'*20)
# test 2
u1=UserProfile(user_id=102,middle_name=None)
print(u1)
print('-'*20)
#test 3
u2=UserProfile(user_id=103,middle_name='kumar')
print(u2)
# Q6. Optional and Non-Nullable
# Create an Employee model with:
#   employee_id: int
#   department: str = "IT"
# Test creating an object without department and with department=None.
# Observe the difference.
# TODO: Write your code below.

class Employee(BaseModel):
    Employee_id:int
    department: str ='IT'

#test 1
e=Employee(Employee_id=101)
print(e)
print('-'*20)
# test 2
try:
    Employee(Employee_id=102,department=None)
except ValidationError as e:
      print(e.error_count())
      for err in e.errors():
            print(err['loc'] ,'-->',err['msg'])


# Q7. Optional and Nullable
# Create a Customer model with:
#   customer_id: int
#   phone_number: str | None = None
# Test the model when phone_number is:
#   a) not supplied
#   b) None
#   c) "9876543210"
# TODO: Write your code below.

class customer(BaseModel):
    customer_id:int
    phone_number:str |None =None
print('-'*20)
#test 1
c=customer(customer_id=101)
print(c)
print('-'*20)
# test 2
c1=customer(customer_id=102,phone_number=None)
print(c1)
print('-'*20)
#test 3
c2=customer(customer_id=103,phone_number='9876543210')
print(c2)


# Q8. Field Description and Required Input
# Create an APIRequest model with:
#   request_text: str, with a Field description
#   user_id: int, explicitly required using Field(...)
#   note: str | None, defaulting to None and with a description
# Create a valid object and print it.
# TODO: Write your code below.

class APIRequest(BaseModel):
    request_text : str =Field(description='imput in string')
    user_id: int =Field(...,description="ghjgj")
    note : str | None = Field(default=None,description="675yggj")

p1 = APIRequest(request_text="ghf",user_id=102)
print(p1)

# Q9. Default Factory for Lists
# Create a ShoppingCart model with:
#   user_id: int
#   items: list[str] using Field(default_factory=list)
# Create two carts without supplying items.
# Add an item to the first cart and prove that the second cart stays empty.
# TODO: Write your code below.

class ShoppingCart(BaseModel):
    user_id :int
    items :list[str] = Field(default_factory=list)

s=ShoppingCart(user_id=101 ,items=['apple'])
print(s)

s1=ShoppingCart(user_id=102)
print(s1)
# Q10. Validation Errors
# Create a Product model with:
#   product_id: int
#   name: str
#   price: float
# Pass invalid values for at least two fields.
# Catch ValidationError and print:
#   e.error_count()
#   each error's loc, type, and msg
# TODO: Write your code below.
print('-'*20)
class product(BaseModel):
    product_id :int
    name :str
    price :float
try:
  product(product_id=101,name=21,price='xyz')
except ValidationError as e:

      print(e.error_count())
      for err in e.errors():
            print(err['loc'] ,'-->',err['msg'])





# ============================================================
# MEDIUM LEVEL — QUESTIONS 11 TO 20
# ============================================================

# Q11. Numeric Field Constraints
# Create a TrainingConfig model with:
#   experiment_id: int, greater than 0 and at most 5000
#   batch_size: int, greater than 0 and a multiple of 8
#   learning_rate: float, greater than 0 and at most 1
# Test one valid and at least three invalid combinations.
# TODO: Write your code below.

print('-'*20)
class TrainingConfig(BaseModel):
    experiment_id: int =Field(gt=0 ,lt=5000)
    batch_size :int =Field(gt=0,multiple_of=8)
    learning_rate :float = Field(gt=0,lt=1)

t=TrainingConfig(experiment_id=20,batch_size=32,learning_rate=0.44)
print(t)
print('-'*20)
try:
    TrainingConfig(experiment_id=5500,batch_size=30,learning_rate=1.44)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg'])



# Q12. Decimal Budget Validation
# Create a ProjectBudget model with:
#   budget: Decimal
# The budget must be greater than 0, have at most 9 total digits,
# and at most 2 decimal places.
# Test values such as Decimal("12500.50"), Decimal("-10.00"),
# and Decimal("12345678.999").
# TODO: Write your code below.
print('-'*20)
from decimal import Decimal
class ProjectBudget(BaseModel):
    budget :Decimal =Field(gt=0, max_digits=9, decimal_places=2)


# valid 
p=ProjectBudget(budget=12500.50)
print(p)

# invalid 
print('-'*20)
try:
    ProjectBudget(budget=-10.00)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg'])


# Q13. Clean Text Using StringConstraints
# Create an Annotated string type named CleanName.
# Requirements:
#   - Remove whitespace from the beginning and end.
#   - Minimum length: 2
#   - Maximum length: 30
#   - Convert text to uppercase.
# Use it in an Employee model and test "  sanket  " and " A ".
# TODO: Write your code below.
print('-'*20)
from typing import Annotated
from pydantic import BaseModel,ValidationError, Field,PositiveInt ,StringConstraints

name = Annotated[str ,StringConstraints(strip_whitespace=True ,min_length=2,max_length=30,to_upper=True)]

class Employees(BaseModel):
     user_id: int
     name:name

e=Employees(user_id=10,name=" tejas ")
print(e)
# Q14. Roll Number Using Regular Expression
# Create an Annotated string type for a roll number.
# Requirements:
#   - 2 to 5 English letters
#   - A hyphen
#   - Exactly 3 digits
#   - Ignore surrounding whitespace by stripping it
# Use pattern: ^[A-Za-z]{2,5}-\d{3}$
# Test: "ab-123", "ABCDE-999", "A-12", and "abcdef-123".
# TODO: Write your code below.

print('-'*20)
from typing import Annotated
from pydantic import BaseModel,ValidationError, Field,PositiveInt ,StringConstraints

cleanname = Annotated[str ,StringConstraints(strip_whitespace=True ,min_length=2,max_length=30,to_upper=True)]
RollNumberVal=Annotated[str,StringConstraints(strip_whitespace=True,to_upper=True,pattern=r'^[A-Za-z]{2,5}-\d{3}$')]

class Employeed(BaseModel):
     name:cleanname
     roll_no:RollNumberVal

#valid
e=Employeed(name= 'tejas   ',roll_no="ABCDE-999")
print(e)
print('-'*10)
# invalid


try:
    Employeed(name= ' tejas   ',roll_no="abcdef-123")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg'])


# Q15. List Length and Item Validation
# Create a Prediction model with:
#   request_id: PositiveInt
#   probabilities: list of floats
# Every probability must be between 0 and 1 inclusive.
# The list must contain at least 2 and at most 10 values.
# Use Annotated and Field for item validation.
# Test valid and invalid lists.
# TODO: Write your code below.
print('-'*20)
from typing import Annotated
from pydantic import BaseModel,ValidationError, Field,PositiveInt ,StringConstraints
probval=Annotated[float,Field(gt=0 ,lt=1)]
class prediction(BaseModel):
      request_id: PositiveInt
      prob:list[probval]=Field(min_length=2,max_length=10)

p=prediction(request_id=12,prob=[0.10,0.11,0.13])
print(p)
     

# Q16. Hide a Field from Object Representation
# Create an APIConfig model with:
#   app_name: str
#   secret_key: str, using Field(repr=False)
# Create an object and print:
#   the object
#   the secret_key attribute
#   model_dump()
# Write a comment explaining what repr=False changes and what it does not.
# TODO: Write your code below.
print('-'*20)
class APIConfig(BaseModel):
     app_name: str
     secret_key: str =Field(repr=False)

a=APIConfig(app_name='skipe',secret_key='abcdv')

print(a)
print(a.secret_key)
print(a.model_dump())

# Q17. Exclude a Field from Serialization
# Create a LoginResponse model with:
#   username: str
#   access_token: str = Field(exclude=True)
#   email: str
# Print the object, access_token, model_dump(), and model_dump_json().
# Explain in a comment why exclude=True is not the same as repr=False.
# TODO: Write your code below.


# Q18. Frozen Field
# Create an Account model with:
#   account_id: int using Field(frozen=True)
#   balance: float
# Create an object, then try to change account_id.
# Catch and display the resulting exception.
# Also try changing balance and observe the difference.
# TODO: Write your code below.
print('-'*20)

class Model(BaseModel):
     account_id : int =Field(frozen=True)
     balance :float

m=Model(account_id=12,balance=200.5)
print(m)
print('-'*20)
try :
   m.account_id=12
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg'])


     

# Q19. Validate Default Values
# Create a Server model with:
#   port: int = Field(default="8000", validate_default=True)
#   server_name: str = "localhost"
# Create an object without passing port and inspect its type.
# Then change the default port to an invalid value and observe the error.
# TODO: Write your code below.
print('-'*20)
class server(BaseModel):
     port :int =Field(default="8000", validate_default=True)
     server_name :str ='localhost'

s=server(server_name='sdfdssf')
print(s)

try:
     server(port='abcdd',server_name='sdfafd')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg'])


# Q20. Error Analysis with Multiple Constraints
# Create a Registration model with:
#   username: string, stripped, uppercase, length 3 to 15
#   age: int, between 18 and 60 inclusive
#   email: str
#   password: str, minimum length 8
# Test an input that breaks at least three rules.
# Print the total error count and each error's field, type, and message.
# TODO: Write your code below.

print('-'*20)
username = Annotated[str ,StringConstraints(strip_whitespace=True ,min_length=3,max_length=15,to_upper=True)]
class Registration(BaseModel):
     username: username
     age :int = Field(gt=18 ,lt=60) 
     email :str
     password :str =Field(min_length=8)

r=Registration(username='  tejas#123',age=21,email='tejas@gmail.com',password='85302832')
print(r)

# ============================================================
# HARD LEVEL — QUESTIONS 21 TO 25
# ============================================================

# Q21. Combined ML Training Configuration
# Create an MLTraining model with:
#   model_name: str, stripped and minimum length 3
#   version: int, greater than 0, default 1
#   learning_rate: float, greater than 0 and at most 1,
#                  and infinity/NaN must not be accepted
#   batch_size: int, positive and a multiple of 8
#   budget: Decimal, positive, max_digits=8, decimal_places=2
# Test one valid input and at least four invalid inputs.
# TODO: Write your code below.
print('-'*20)
mname=Annotated[str ,StringConstraints(strip_whitespace=True ,min_length=3)]

class MLTraining(BaseModel):
     model_name:mname
     version :int =Field(gt=0 ,default=1)
     learning_rate :float =Field(gt=0,lt=1 ,allow_inf_nan=True)
     batch_size :int =Field(gt=0,multiple_of=8)
     budget: Decimal =Field(gt=0 ,max_digits=8,decimal_places=2)
# valid 
m=MLTraining(model_name=' tejas ',version=2,learning_rate=0.01,batch_size=16,budget='1234.22')
print(m)
print('-'*20)
# invalid 
try:
   MLTraining(model_name=' tejas ',version=2,learning_rate=0.01,batch_size=15,budget='1234.22')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg'])

# Q22. Dynamic Default Based on Earlier Fields
# Create a ModelMetadata model with:
#   model_name: str
#   version: int = 1
#   full_name: str generated using default_factory and the validated
#              earlier fields, in the format "model_name:version"
# Create objects with default and custom versions.
# TODO: Write your code below.

print('-'*20)
class ModelMetadata(BaseModel):
     model_name:str
     version : int =1
     full_name : str =Field(default_factory=True)

m=ModelMetadata(model_name='dbdd',version=2,full_name='tejas narkhede')
print(m)


m1=ModelMetadata(model_name='dbdd',full_name='tejas narkhede')
print(m1)


# Q23. Fresh UUID and Timestamp for Every Object
# Create a Job model with:
#   job_id: UUID generated using Field(default_factory=uuid4)
#   created_at: datetime generated using a lambda with datetime.now(UTC)
#   job_name: str
# Create two objects and verify that their UUIDs and timestamps differ.
# TODO: Write your code below.

print('-'*20)
from uuid import UUID,uuid4
from datetime import datetime,UTC

class job(BaseModel):
    job_id: UUID =Field(default_factory=uuid4)
    created_at: datetime=Field(default_factory=lambda:datetime.now(UTC))
    job_name:str 

j1=job(job_name='ai_engg')
j2=job(job_name='ml_engg')


print(j1)
print(j2)


# Q24. Nested List Validation and Hidden Internal Data
# Create an Experiment model with:
#   experiment_id: PositiveInt
#   scores: list of floats, each between 0 and 1
#   internal_vectors: list of floats, hidden from repr using repr=False
#   private_notes: str, excluded from model_dump using exclude=True
# Require scores to contain 2 to 8 values.
# Test valid and invalid data. Print the object and model_dump().
# TODO: Write your code below.
print('-'*20)
scored=Annotated[float,Field(gt=0,lt=1)]
class Expermental(BaseModel):
     Expermental_id:PositiveInt
     scores: list [scored] =Field(min_length=2,max_length=8)
     internal_vectors:list[float] =Field(repr=False)
     private_notes :str =Field(exclude=True)

e=Expermental(Expermental_id=101,scores=[0.10,0.12],internal_vectors=[0.12,0.15],private_notes='tejas')
print(e) 

# Q25. Full Validation Challenge
# Create an EmployeeRecord model with:
#   employee_id: positive integer
#   name: stripped, title/uppercase text, 2 to 40 characters
#   email: string with a reasonable email-like pattern
#   experience: float, from 0 to 40 inclusive
#   salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   department: str with default "GENERAL"
#   api_secret: str excluded from serialization
#   record_id: UUID generated with default_factory
# Test:
#   a) valid employee data
#   b) invalid employee data
#   c) model_dump() output
#   d) whether two records receive different UUIDs
# TODO: Write your code below.
print('-'*20)
cname=Annotated[str,StringConstraints(strip_whitespace=True,to_upper=True,min_length=2,max_length=40)]
eml=Annotated[str,StringConstraints(pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]
class EmployeeRecord(BaseModel):
     employee_id: PositiveInt
     name: cname
     email: eml 
     experience: float=Field(ge=0,le=40)
     salary: Decimal= Field(gt=0,max_digits=9,decimal_places=2)
     department: str = "GENERAL"
     api_secret: str = Field(exclude=True)
     record_id: UUID =Field(default_factory=uuid4)

e1 = EmployeeRecord(employee_id=101,name="  tejas narkhede  ",email="tejas@gmail.com",experience=2.5,salary=45000.50,api_secret="secret123"
)

print(e1)
print(e1.model_dump())

# ============================================================
# COMPANY / REAL-WORLD SCENARIOS — QUESTIONS 26 TO 30
# These are the final five questions. Treat them like small tasks
# assigned by a software development team.
# ============================================================

# Q26. Company HR — Employee Onboarding API
# Scenario:
# Your company is building an employee onboarding API. The API receives
# employee details from a web form.
#
# Create an EmployeeOnboarding model with:
#   employee_id: PositiveInt
#   full_name: stripped string, 3 to 50 characters
#   email: string validated with a suitable email-like pattern
#   age: int, 18 to 60 inclusive
#   department: one of the strings "IT", "HR", "FINANCE", "SALES"
#   joining_salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   temporary_password: excluded from serialization
#   created_at: current UTC datetime generated separately for each object
#
# Requirements:
#   1. Test a valid employee.
#   2. Test invalid age, salary, and email.
#   3. Print validation errors clearly.
#   4. Show model_dump() and confirm the temporary password is absent.
# TODO: Write your code below.
print('-'*20)
from typing import Literal
funame=Annotated[str,StringConstraints(strip_whitespace=True,min_length=3,max_length=50)]
emil=Annotated[str,StringConstraints(pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]
class EmployeeOnboarding(BaseModel):
     employee_id: PositiveInt
     full_name: funame
     email: emil
     age: int=Field(gt=18 ,lt=60) 
     department: Literal["IT", "HR", "FINANCE", "SALES"]
     joining_salary: Decimal= Field(gt=0,max_digits=9,decimal_places=2)
     temporary_password: str = Field(exclude=True)
     created_at: datetime=Field(default_factory=lambda:datetime.now(UTC))
# valid 
e10=EmployeeOnboarding(employee_id=101,full_name='Tejas Narkhede ',email="tejas@gmail.com",age=21,department='IT',joining_salary=55000.50,temporary_password='Tejas@123')
print(e10)

#invalid 
print('-'*20)
try :
     EmployeeOnboarding(employee_id=101,full_name='Tejas Narkhede ',email="tejasgmail.com",age=21.5,department='IT',joining_salary=55000,temporary_password='Tejas@123')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg']) 
print('-'*20)      
print(e10.model_dump())

# Q27. E-commerce Company — Product Inventory API
# Scenario:
# An online shopping company needs to validate products before saving them.
#
# Create an InventoryProduct model with:
#   product_id: PositiveInt
#   product_name: stripped string, 3 to 60 characters
#   price: Decimal, greater than 0, max_digits=10, decimal_places=2
#   discount_percent: float from 0 to 80 inclusive
#   stock_quantity: int, greater than or equal to 0
#   tags: list[str], default_factory=list, maximum 8 tags
#   supplier_api_key: excluded from serialized output
#
# Requirements:
#   1. Create two products without tags and prove their lists are independent.
#   2. Test a product with invalid price, discount, and stock.
#   3. Print the product and its model_dump().
# TODO: Write your code below.
print('-'*20)  
pname=Annotated[str,StringConstraints(strip_whitespace=True,min_length=3,max_length=60)]
class InventoryProduct(BaseModel):
      product_id: PositiveInt
      product_name: pname
      price: Decimal= Field(gt=0,max_digits=10,decimal_places=2)
      discount_percent: float =Field(gt=0,lt=80)
      stock_quantity: int =Field(ge=0)
      tags: list[str] =Field(default_factory=list,max_length=8)
      supplier_api_key: str = Field(exclude=True)

# valid
i=InventoryProduct(product_id=101,product_name='pohe',price=250.00,discount_percent=0.1,stock_quantity=5,tags=['iso','tata'],supplier_api_key='tejas')
print(i)
print('-'*20)
# invalid

try:
     InventoryProduct(product_id=101,product_name='pohe',price='xc',discount_percent=90,stock_quantity=0,tags=['iso','tata'],supplier_api_key='tejas')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg']) 
print('-'*20)
# dump
print(i.model_dump())

     

# Q28. FinTech Company — Payment Request Validation
# Scenario:
# A payment service must validate payment requests before processing them.
#
# Create a PaymentRequest model with:
#   transaction_id: UUID generated using default_factory=uuid4
#   customer_id: PositiveInt
#   amount: Decimal, greater than 0, max_digits=10, decimal_places=2
#   currency: exactly 3 uppercase letters
#   payment_method: "CARD", "UPI", or "NETBANKING"
#   idempotency_key: stripped string, length 10 to 50
#   card_secret: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Test valid CARD and UPI requests.
#   2. Test invalid amount, currency, and payment method.
#   3. Catch ValidationError and print all error details.
#   4. Verify card_secret does not appear in model_dump().
# TODO: Write your code below.'

key= Annotated[str ,StringConstraints(strip_whitespace=True,min_length=10,max_length=50)]
curr=Annotated[str ,StringConstraints(strip_whitespace=True,min_length=3,max_length=3,to_upper=True)]
class PaymentRequest(BaseModel):
     transaction_id: UUID =Field(default_factory=uuid4)
     customer_id: PositiveInt
     amount: Decimal = Field(gt=0,max_digits=10,decimal_places=2)
     currency: curr
     payment_method:Literal[ "CARD", "UPI", "NETBANKING"]
     idempotency_key: key
     card_secret: str =Field(exclude=True)
     created_at: datetime=Field(default_factory=lambda:datetime.now(UTC))
#valid
p1=PaymentRequest(customer_id=101,amount=200.50,currency='INR',payment_method='CARD',idempotency_key='tejas@1234',card_secret='123')

print(p1)


print('-'*20)
# invalid
try :
     PaymentRequest(customer_id=101,amount=2000,currency='Rs',payment_method='dsdsd',idempotency_key='tejas@1234',card_secret='123')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg']) 

print('-'*20)
# dump
print(p1.model_dump())

# Q29. AI/ML Company — Model Training Job API
# Scenario:
# An ML platform accepts training jobs from data scientists.
#
# Create a TrainingJob model with:
#   job_id: UUID generated using default_factory
#   experiment_name: stripped string, 3 to 50 characters
#   parent_run_id: str | None (required key; None is allowed)
#   learning_rate: float, greater than 0 and at most 1,
#                  allow_inf_nan=False, default 0.001
#   batch_size: positive integer and multiple of 8
#   epochs: int, from 1 to 500
#   budget: Decimal, greater than 0, max_digits=9, decimal_places=2
#   metrics: dict[str, float] using default_factory=dict
#   access_token: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Create two jobs and verify different job IDs.
#   2. Test parent_run_id=None and a string run ID.
#   3. Test invalid learning rate, batch size, epochs, and budget.
#   4. Add metrics to one job and confirm the other job's dictionary
#      is not affected.
#   5. Print model_dump() and confirm access_token is absent.
# TODO: Write your code below.
ename=Annotated[str,StringConstraints(strip_whitespace=True,min_length=3,max_length=60)]
class TrainingJob(BaseModel):
     job_id: UUID = Field(default_factory=uuid4)
     experiment_name: ename
     parent_run_id: str | None 
     learning_rate: float =Field(gt=0 ,lt=1,allow_inf_nan=True,default=0.001)
     batch_size:int = Field(gt=0,multiple_of=8)
     epochs: int = Field(gt=1 ,lt=500)
     budget: Decimal = Field(gt=0,max_digits=9,decimal_places=2)
     metrics: dict[str, float] =Field(default_factory=dict)
     access_token: str =Field(exclude=True)
     created_at: datetime=Field(default_factory=lambda:datetime.now(UTC))


# valid 
t1=TrainingJob(job_id =uuid4(),experiment_name='  tejas  ',parent_run_id=None,learning_rate=0.001,batch_size=32,epochs=125,budget=200.25,metrices={
        "accuracy": 0.95,
        "loss": 0.05
    },access_token='tejas@123')

print(t1)
print('-'*20)
# invalid 
try:
     TrainingJob(job_id =uuid4(),experiment_name='  tejas  ',parent_run_id=None,learning_rate=1000.001,batch_size=22,epochs=125,budget=20025,metrices={
        "accuracy": 0.95,
        "loss": 0.05
    },access_token='tejas@123')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
                print(err['loc'] ,'-->',err['msg']) 

print('-'*20)
# dump
print(t1.model_dump())
    
     

# Q30. SaaS Company — User Registration and API Profile
# Scenario:
# Your company is developing a SaaS application. A registration endpoint
# receives user details and creates a public API response.
#
# Create two models:
#
# A. UserRegistration:
#   user_id: PositiveInt
#   username: stripped, uppercase string, 3 to 20 characters
#   email: string validated with a suitable email-like pattern
#   age: int, at least 18
#   password: str, minimum 10 characters, excluded from serialization
#   phone_number: str | None = None
#   account_type: "FREE", "PRO", or "ENTERPRISE"
#   created_at: current UTC datetime generated per object
#   is_active: bool = True
#
# B. PublicUserResponse:
#   user_id: int
#   username: str
#   email: str
#   account_type: str
#   is_active: bool
#   created_at: datetime
#
# Requirements:
#   1. Validate a correct registration request.
#   2. Test missing required fields and invalid values.
#   3. Test phone_number both when omitted and when None is supplied.
#   4. Ensure password is not included in serialized registration output.
#   5. Build a PublicUserResponse using only safe public data from the
#      validated registration object.
#   6. Print the public response as a dictionary and JSON.
#   7. Explain in comments why an API should return a dedicated public
#      response model instead of exposing internal fields.
# TODO: Write your code below.

print('-'*20)
uname=Annotated[str,StringConstraints(strip_whitespace=True,min_length=3,max_length=20,to_upper=True)]
emml=Annotated[str,StringConstraints(pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]
class UserRegistration(BaseModel):
     user_id: PositiveInt
     username: uname
     email: emml
     age: int =Field(ge=18)
     password: str =Field(min_length=10,exclude=True)
     phone_number: str | None = None
     account_type:Literal ["FREE", "PRO", "ENTERPRISE"]
     created_at: datetime=Field(default_factory=lambda:datetime.now(UTC))
     is_active: bool = True
     
class PublicUserResponse(BaseModel):
      user_id: int
      username: str
      email: str
      account_type: str
      is_active: bool
      created_at: datetime
print('-'*20)
u1=UserRegistration(user_id=101,username='tejas@123',email='tejas@gmail.com',age=21,password='tejas@1234',phone_number=None,account_type='PRO')
print(u1)
print('-'*20)
p2=PublicUserResponse(user_id=u1.user_id,username=u1.username,email=u1.email,account_type=u1.account_type,is_active=u1.is_active,created_at=u1.created_at)
print(p2)

print('-'*20)
print(p2.model_dump())

# ============================================================
# END OF WORKSHEET
# ============================================================
#
# SELF-CHECK AFTER COMPLETING ALL 30 QUESTIONS
#
# [ ] I can create a BaseModel and validate Python data types.
# [ ] I understand strict mode and normal/lax coercion.
# [ ] I understand required vs nullable vs optional fields.
# [ ] I can use default values and default_factory correctly.
# [ ] I can validate default values with validate_default=True.
# [ ] I can use gt, ge, lt, le, multiple_of, max_digits,
#     decimal_places, and allow_inf_nan.
# [ ] I can use Annotated and StringConstraints.
# [ ] I can write and understand simple regular expressions.
# [ ] I can validate list length and each list item.
# [ ] I understand repr=False, frozen=True, and exclude=True.
# [ ] I can catch ValidationError and inspect errors().
# [ ] I can build a model for a realistic API request and response.
#
# Recommended practice:
# For every question, test at least one valid input and one invalid
# input. For company scenarios, test missing fields, None values,
# boundary values, and serialization output.
