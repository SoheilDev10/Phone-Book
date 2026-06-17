from fastapi import FastAPI,Depends,HTTPException
from pydantic import BaseModel,Field,EmailStr
from typing import Optional

app=FastAPI()

class UserCreater(BaseModel):
    username:str=Field(min_length=3,max_length=20,examples="ali123")
    password:str=Field(min_length=8,max_digits=20,examples="mypass123")

class ContactsCreater(BaseModel):
    name:str=Field(min_length=3,max_length=30,examples="amir...")
    phone:str=Field(max_length=15,pattern=r'^09[0-9]{9}$',examples="09122544781")
    email:EmailStr=Field(examples="name@gmail.com")
    group:Optional[str]="عمومی"