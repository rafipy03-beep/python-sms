from sqlalchemy import Column, Integer,String
from database import Base
class Course(Base):
    __tablename__ = "courses"
    id= Column(Integer, primary_key=True, autoincrement=True)
    name= Column(String(50))
    std_roll=Column(String(50), unique=True, nullable=False)
    english_score=Column(Integer)
    math__score=Column(Integer)
    science__score=Column(Integer)