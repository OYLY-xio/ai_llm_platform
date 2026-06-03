from sqlalchemy import Column,Integer,String,DateTime
from database import Base

class User(Base):
    __tablename__="user"
    id=Column(Integer,primary_key=True,autoincrement=True)
    username=Column(String(50),unique=True)
    password=Column(String(128))
    role=Column(String(20),default="user")
    daily_limit=Column(Integer,default=20)
    used_count=Column(Integer,default=0)