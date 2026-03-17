from pydantic import BaseModel ,EmailStr
#from typing import

class User(BaseModel):
  name:str
  age:int
  email:EmailStr

