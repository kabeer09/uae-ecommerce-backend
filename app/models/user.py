from sqlalchemy import Column,Integer,String,Boolean
from app.db.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True,index=True)
    username = Column(String,nullable=False)
    email = Column(String,nullable=False)
    password = Column(String(255))
    is_admin = Column(Boolean,default=False)
    