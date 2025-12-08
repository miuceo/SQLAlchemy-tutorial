import json
import datetime
import string

from sqlalchemy import select
from sqlalchemy.orm import Session

from main import (
    engine,
    Course, Student,
    Company, Employee
)

chars = string.ascii_letters + " -'"

def check_course_name(name: str) -> bool:
    with Session(engine) as db:
        if not name.strip().lower():
            return False
        
        stmt = select(Course).where(Course.name == name.strip().lower())
        course = db.scalars(stmt).first()
        
        if course:
            return False
        
        return True
    

def check_company_name(name: str) -> bool:
    with Session(engine) as db:
        if not name.strip().lower():
            return False
        
        stmt = select(Company).where(Course.name == name.strip().lower())
        course = db.scalars(stmt).first()
        
        if course:
            return False
        
        return True
        

def check_year(year: int) -> bool:
    current_year = datetime.datetime.now().year
    if year < 1950 or year > current_year:
        return False
    return True


def check_student_fullname(fullname: str) -> bool:
    parts = fullname.strip().split(" ")
    if len(parts) < 2 and len(parts) > 4:
        return False
    
    for part in parts:
        for char in parts:
            if not char in chars:
                return False
            
    return True
        
        
def insert_course(name: str, students: list[Student]) -> None:
    with Session(engine) as db:
        try:
            assert check_course_name(name), "Course name is not valid!"
            
            for student in students:
                assert check_student_fullname(student.get('fullname')), "Student fullname is not valid!"
                assert check_year(student.get('year')), "Student year is not valid!"
            
            db.add(
                Course(
                    name=name,
                    students = [
                        Student(
                            fullname = student.get('fullname'),
                            year = student.get('year')
                        )
                        for student in students
                    ]
                )
            )
            db.commit()
            
            print("Added successfully!")
            
        except Exception as e:
            raise Exception("Provided information is not correct!", e)
    

def update_course(course_id: int, new_name: str) -> None:
    with Session(engine) as db:
        try:
            assert check_course_name(new_name), "Course name is not valid!"
            
            course = db.query(Course).get(ident=course_id)
            assert course is not None, "Course not found!"
            
            course.name = new_name  
            db.commit()
            
        except Exception as e:
            raise Exception("Provided information is not correct!", e) 
        
        
def delete_course(course_id: int) -> None:
    with Session(engine) as db:
        try:
            course = db.query(Course).get(ident=course_id)
            assert course is not None, "Course not found!"
            
            db.delete(course)
            db.commit()
            
        except Exception as e:
            raise Exception("Provided information is not correct!", e)
        

def list_courses() -> list[Course]:
    with Session(engine) as db:
        stmt = select(Course)
        courses = db.scalars(stmt).all()
        return courses
         

def insert_student(fullname: str, year: int, course_id: int) -> None:
    with Session(engine) as db:
        try:
            assert check_student_fullname(fullname), "Student fullname is not valid!"
            assert check_year(year), "Student year is not valid!"
            
            course = db.query(Course).get(ident=course_id)
            assert course is not None, "Course not found"
            print(course.id)
            
            student = Student(
                fullname = fullname,
                year = year,
                course_id = course.id
            )
            
            db.add(student)
            db.commit()

        except Exception as e:
            raise Exception("Provided informations are not correct!", e)
        

def update_student(student_id: int, new_fullname: str, new_year: int) -> None:
    with Session(engine) as db:
        try:
            if new_fullname:
                assert check_student_fullname(new_fullname), "Student fullname is not valid!"
            if new_year:
                assert check_year(new_year), "Student year is not valid!"
            
            student = db.query(Student).get(ident=student_id)
            assert student is not None, "Student not found!"
            
            if new_fullname:
                student.fullname = new_fullname
            if new_year:
                student.year = new_year
                
            db.commit()
            
        except Exception as e:
            raise Exception("Provided information is not correct!", e)
        

def delete_student(student_id: int) -> None:
    with Session(engine) as db:
        try:
            student = db.query(Student).get(ident=student_id)
            assert student is not None, "Student not found!"
            
            db.delete(student)
            db.commit()
            
        except Exception as e:
            raise Exception("Provided information is not correct!", e)
    
