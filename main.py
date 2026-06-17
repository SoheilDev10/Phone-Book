from fastapi import FastAPI,Depends,HTTPException
from pydantic import BaseModel,Field,EmailStr
from typing import Optional
import models
from database import Base,SessionLocal,engine
from sqlalchemy.orm import Session

app=FastAPI()
models.Base.metadata.create_all(bind=engine)
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
class UserCreater(BaseModel):
    username:str=Field(min_length=3,max_length=20,examples="ali123")
    password:str=Field(min_length=8,max_length=20,examples="mypass123")

class ContactsCreater(BaseModel):
    name:str=Field(min_length=3,max_length=30,examples="amir...")
    phone:str=Field(max_length=11,pattern=r'^09[0-9]{9}$',examples="09122544781")
    email:EmailStr=Field(examples="name@gmail.com")
    group:Optional[str]="عمومی"

@app.get("/")
def say_hello():
    return{"Welcome to phone book"}

@app.get("/users")
def read_users(db:Session=Depends(get_db)):
    return db.query(models.Users).all()

@app.post("/users")
def create_user(users:UserCreater,db:Session=Depends(get_db)):
    user=models.Users()
    user.username=users.username
    user.password=users.password
    db.add(user)
    db.commit()