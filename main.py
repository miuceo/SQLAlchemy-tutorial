import json
import datetime

from typing import (
    List,
    Optional
)

from sqlalchemy import (
    String,
    ForeignKey,
    create_engine,
    select
)
from sqlalchemy.orm import (
    DeclarativeBase, 
    Session,
    Mapped, 
    mapped_column,
    relationship
)


class Base(DeclarativeBase):
    pass


class Course(Base):
    __tablename__ = 'course'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    students: Mapped[List['Student']] = relationship(
        back_populates='course', cascade="all, delete-orphan",
    )
    
    def __repr__(self):
        return self.name


class Student(Base):
    __tablename__ = 'student'
    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str] = mapped_column(String(50))
    year: Mapped[int] = mapped_column()
    course_id: Mapped[int] = mapped_column(ForeignKey('course.id'))
    course: Mapped['Course'] = relationship(back_populates='students')
    
    def __repr__(self):
        return f"{self.fullname} - {self.course}"
    

class Company(Base):
    __tablename__ = 'company'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    year: Mapped[int] = mapped_column()
    employees: Mapped[List['Employee']] = relationship(
        back_populates='company', cascade='all, delete-orphan',
    )
    
    def __repr__(self):
        return self.name
    

class Employee(Base):
    __tablename__ = 'employee'
    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str] = mapped_column(String(50))
    year: Mapped[int] = mapped_column()
    company_id: Mapped[int] = mapped_column(ForeignKey("company.id"))
    company: Mapped['Company'] = relationship(back_populates='employees')

engine = create_engine("sqlite:///db.sqlite", echo=False)
Base.metadata.create_all(engine)
