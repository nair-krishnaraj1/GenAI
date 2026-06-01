from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

stu=[]
class Students(BaseModel):
    name: str
    enrollment:int
    course: str

@app.post("/PostStudents/")
def create_student(student:Students):
    stu.append( student.dict())
    return{
        "msg":"Student added successfully",
        "data":stu
    }

@app.get("/GetStudents/")
def get_student():
    return{
        "msg":"Student Retrieved Successfully",
        "data":stu
    }
@app.get("/getStudentsById/{enrollment}")
def get_student_by_id(enrollment: int):
    for student in stu:
        if student["enrollment"]==enrollment:
            return{
                "msg":"Student data retrieved successfully",
                "data":student
            }
    return{
        "msg":"student not found"
    }

@app.put("/PutStudents/{enrollment}")
def update_student(enrollment:int,updated_student:Students):
    for student in stu:
        if student["enrollment"]==enrollment:
            student["enrollment"]=updated_student.enrollment
            student["name"]=updated_student.name
            student["course"]=updated_student.course
            return{
                   "msg":"data updated successfully",
                   "data":student
            }
    return{
      "msg":"Student not found"
    }

@app.delete("/DeleteStudent/{enrollment}")
def delete_student_by_id(enrollment: int):
    for student in stu:
        if student["enrollment"]==enrollment:
            stu.remove(student)
            return{
                "msg":"Student data deleted successfully",
                "data":stu
            }
    return{
        "msg":"student not found"
    }

app.delete("/DeleteAllStudents/{enrollment}")
def delete_student_all_students():
    stu.clear()
    return{
            "msg":"Student data deleted successfully",
            "data":stu
              
        }
