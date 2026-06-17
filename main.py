from fastapi import FastAPI,Depends
from pydantic import BaseModel,Field

app=FastAPI()

class UserCreater(BaseModel):
    username:str=Field(min_length=3,max_length=20,examples="ali123")
    password:str=Field(min_length=8,max_digits=20,examples="mypass123")
