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

chars = chars = string.ascii_letters + " -'‘’ʻʼ"



def check_course_name(name: str) -> bool:
    with Session(engine) as db:
        name = name.strip().lower()
        if not name:
            return False
        
        stmt = select(Course).where(Course.name == name)
        return db.scalars(stmt).first() is None
    

def check_company_name(name: str) -> bool:
    with Session(engine) as db:
        name = name.strip().lower()
        if not name:
            return False
        
        stmt = select(Company).where(Company.name == name)
        return db.scalars(stmt).first() is None
        

def check_year(year: int) -> bool:
    current_year = datetime.datetime.now().year
    return 1950 <= year <= current_year


def check_fullname(fullname: str) -> bool:
    parts = fullname.strip().split(" ")
    if len(parts) < 2 or len(parts) > 4:
        return False
    
    for part in parts:
        for char in part:
            if char not in chars:
                return False
            
    return True


def insert_course(name: str, students: list[dict]) -> None:
    with Session(engine) as db:
        try:
            assert check_course_name(name), "Course name is not valid!"
            
            for student in students:
                assert check_fullname(student["fullname"]), "Student fullname is not valid!"
                assert check_year(student["year"]), "Student year is not valid!"
            
            db.add(
                Course(
                    name=name,
                    students=[
                        Student(
                            fullname=student["fullname"],
                            year=student["year"]
                        )
                        for student in students
                    ]
                )
            )
            db.commit()
            print("Added successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
    

def update_course(course_id: int, new_name: str) -> None:
    with Session(engine) as db:
        try:
            assert check_course_name(new_name), "Course name is not valid!"
            
            course = db.get(Course, course_id)
            assert course is not None, "Course not found!"
            
            course.name = new_name  
            db.commit()
            print("Updated successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def delete_course(course_id: int) -> None:
    with Session(engine) as db:
        try:
            course = db.get(Course, course_id)
            assert course is not None, "Course not found!"
            
            db.delete(course)
            db.commit()
            print("Deleted successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e


def list_courses() -> list[Course]:
    with Session(engine) as db:
        return db.scalars(select(Course)).all()


def insert_student(fullname: str, year: int, course_id: int) -> None:
    with Session(engine) as db:
        try:
            assert check_fullname(fullname), "Student fullname is not valid!"
            assert check_year(year), "Student year is not valid!"
            
            course = db.get(Course, course_id)
            assert course is not None, "Course not found!"
            
            db.add(Student(fullname=fullname, year=year, course_id=course_id))
            db.commit()
            print("Added successfully!")

        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def update_student(student_id: int, new_fullname: str, new_year: int) -> None:
    with Session(engine) as db:
        try:
            student = db.get(Student, student_id)
            assert student is not None, "Student not found!"
            
            if new_fullname:
                assert check_fullname(new_fullname), "Student fullname is not valid!"
                student.fullname = new_fullname
            
            if new_year:
                assert check_year(new_year), "Student year is not valid!"
                student.year = new_year
                
            db.commit()
            print("Updated successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def delete_student(student_id: int) -> None:
    with Session(engine) as db:
        try:
            student = db.get(Student, student_id)
            assert student is not None, "Student not found!"
            
            db.delete(student)
            db.commit()
            print("Deleted successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
    
    
def list_students() -> list[Student]:
    with Session(engine) as db:
        return db.scalars(select(Student)).all()


def insert_company(name: str, year: int, employees: list[dict]) -> None:
    with Session(engine) as db:
        try:
            assert check_company_name(name), "Company name is not valid!"
            assert check_year(year), "Company year is not valid!"
            
            for employee in employees:
                assert check_fullname(employee["fullname"]), "Employee fullname is not valid!"
                assert check_year(employee["year"]), "Employee year is not valid!"
            
            db.add(
                Company(
                    name=name,
                    year=year,
                    employees=[
                        Employee(
                            fullname=employee["fullname"],
                            year=employee["year"]
                        )
                        for employee in employees
                    ]
                )
            )
            db.commit()
            print("Added successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def update_company(company_id: int, new_name: str, new_year: int) -> None:
    with Session(engine) as db:
        try:
            company = db.get(Company, company_id)
            assert company is not None, "Company not found!"
            
            if new_name:
                assert check_company_name(new_name)
                company.name = new_name  
            if new_year:
                assert check_year(new_year)
                company.year = new_year
                
            db.commit()
            print("Updated successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def delete_company(company_id: int) -> None:
    with Session(engine) as db:
        try:
            company = db.get(Company, company_id)
            assert company is not None, "Company not found!"
            
            db.delete(company)
            db.commit()
            print("Deleted successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def list_companies() -> list[Company]:
    with Session(engine) as db:
        return db.scalars(select(Company)).all()


def insert_employee(fullname: str, year: int, company_id: int) -> None:
    with Session(engine) as db:
        try:
            assert check_fullname(fullname), "Employee fullname is not valid!"
            assert check_year(year), "Employee year is not valid!"
            
            company = db.get(Company, company_id)
            assert company is not None, "Company not found!"
            
            db.add(Employee(fullname=fullname, year=year, company_id=company_id))
            db.commit()
            print("Added successfully!")

        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def update_employee(employee_id: int, new_fullname: str, new_year: int) -> None:
    with Session(engine) as db:
        try:
            employee = db.get(Employee, employee_id)
            assert employee is not None, "Employee not found!"
            
            if new_fullname:
                assert check_fullname(new_fullname)
                employee.fullname = new_fullname
            
            if new_year:
                assert check_year(new_year)
                employee.year = new_year
                
            db.commit()
            print("Updated successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def delete_employee(employee_id: int) -> None:
    with Session(engine) as db:
        try:
            employee = db.get(Employee, employee_id)
            assert employee is not None, "Employee not found!"
            
            db.delete(employee)
            db.commit()
            print("Deleted successfully!")
            
        except Exception as e:
            raise Exception(f"Provided information is not correct! -> {e}") from e
        

def list_employees() -> list[Employee]:
    with Session(engine) as db:
        return db.scalars(select(Employee)).all()



with open("data.json", "r") as f:
    data = json.load(f)

    students = data.get("students", [])
    courses = data.get("courses", [])
    companies = data.get("companies", [])
    employees = data.get("employees", [])

    for i in range(len(courses)):
        insert_course(
            name=courses[i]["name"],
            students=students[i:i+2],
        )

        insert_company(
            name=companies[i]["company"],
            year=companies[i]["year"],
            employees=employees[i:i+2],
        )

    for i in range(5):
        s = students[-i-1]
        insert_student(s["fullname"], s["year"], s["course_id"])

        e = employees[-i-1]
        insert_employee(e["fullname"], e["year"], e["company_id"])
