from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from .db import Base

class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    clazz = Column('class', String(100), nullable=False)
    created_on = Column(DateTime(timezone=True), server_default=func.now())

class FaceEncoding(Base):
    __tablename__ = 'face_encodings'
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey('students.id'))
    encoding = Column(Text, nullable=False)  # store JSON as text

class Attendance(Base):
    __tablename__ = 'attendance'
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey('students.id'))
    clazz = Column('class', String(100))
    recorded_at = Column(DateTime(timezone=True), server_default=func.now())
    method = Column(String(50), default='face')
