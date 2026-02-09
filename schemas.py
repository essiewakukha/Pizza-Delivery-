from pydantic import BaseModel, EmailStr
from typing import Optional

#schema for user signup
class SignupModel(BaseModel):
    #id:Optional[int]
    username:str
    email:EmailStr
    password:str
    is_staff:Optional[bool] = False
    is_active:Optional[bool] = True

    class Config: 
        orm_mode = True

#schema config to work with ORM models
class UserOutputModel(BaseModel):
    id:int
    username:str
    email:EmailStr
    is_staff:bool
    is_active:bool

    class Config:  
        orm_mode = True


'''class Config:  
   from_attributes = True
schema_extra={
        'example':{
            "id":1,
            "username":"johndoe",
            "email":"johndoe@gmail.com",
            "is_staff":False,
            "is_active":True
        }
    }'''

#JWT token schema
class Setting(BaseModel):
    authjwt_secret_key:str='0a0cd02539afcaf8985cd33ea58ae94a954cf3967833ec0a7e82eb6be440777f'

class LoginModel(BaseModel):
    username:str
    password:str
