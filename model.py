from sqlalchemy import Column, Integer, String

from database import Base


class Student(Base):
    __tablename__ = "students"
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    email = Column(String(150), nullable=False)
    roll = Column(Integer, primary_key=True, autoincrement=False)
    session = Column(String(20), nullable=False)
    english_score = Column(Integer, nullable=False)
    math_score = Column(Integer, nullable=False)
    history_score = Column(Integer, nullable=False)
