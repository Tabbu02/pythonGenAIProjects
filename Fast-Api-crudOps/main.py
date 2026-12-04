from fastapi import FastAPI
from pydantic import BaseModel
from StudentService import StudentService

app = FastAPI()
service=StudentService()

class StudentRequest(BaseModel):
    name: str
    course: str
    fee: int

@app.get("/student")
def get_all_student():
        return service.get_students()

@app.get("/student/{id}")
def get_student_by_id(id: int):
        return service.get_student(id)

@app.post("/student")
def create_student(student: StudentRequest):
        return service.add_student(student.name, student.course, student.fee)