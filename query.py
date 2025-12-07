import json
import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from main import (
    engine,
    Course, Student,
    Company, Employee
)

def insert_course(name: str, students: list[Student]) -> None:
    with Session(engine) as db:
        try:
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
            raise Exception("Provided informations are not correct!", e)
    
    
def insert_student(fullname: str, year: int, course_id: int):
    with Session(engine) as db:
        try:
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

    
    
