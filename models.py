from sqlalchemy import Column,Integer,String
from database import Base

class Users(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    username=Column(String(20),nullable=False)
    password=Column(String(20),nullable=False)

class Contacts(Base):
    __tablename__="contacts"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(30),nullable=False)
    phone=Column(String(11),nullable=False)
    email=Column(String,nullable=False)
    group=Column(String(20),nullable=True)
