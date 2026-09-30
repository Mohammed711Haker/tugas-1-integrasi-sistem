from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# MODEL DATA
class Student(BaseModel):
    nama: str
    alamat: str
    ipk: float
    semester: int
    hobi: str


# SIMULASI DATABASE
students_db = {}


# ROOT
@app.get("/")
def read_root():
    return {"message": "Student API"}


# CREATE (POST)
@app.post("/students/{student_id}")
async def create_student(student_id: int, student: Student):

    if student_id in students_db:
        return {"error": "Student already exists"}

    students_db[student_id] = student.model_dump()

    return {
        "message": "Student created successfully",
        "student": students_db[student_id]
    }


# READ (GET)
@app.get("/students/{student_id}")
async def read_student(student_id: int):

    if student_id not in students_db:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "student_id": student_id,
        "student": students_db[student_id]
    }


# UPDATE (PUT)
@app.put("/students/{student_id}")
async def update_student(student_id: int, student: Student):

    if student_id not in students_db:
        return {"error": "Student not found"}

    students_db[student_id] = student.model_dump()

    return {
        "message": "Student updated successfully",
        "student": students_db[student_id]
    }


# DELETE (DELETE)
@app.delete("/students/{student_id}")
async def delete_student(student_id: int):

    if student_id not in students_db:
        return {"error": "Student not found"}

    deleted_student = students_db.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "deleted_student": deleted_student
    }