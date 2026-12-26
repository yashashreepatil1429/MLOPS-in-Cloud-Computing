
#get method
from fastapi import FastAPI
app=FastAPI()
@app.get('/')
def home():
    return {"message": "Hello, World!"}

# get method
@app.get("/about")
def about():
    return {"message": "This is the about page."}

#get method
@app.get("/docs")
def docs():
    return {"message": "This is the docs page."}

#Program
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class Student(BaseModel):
    name:str
    age:int
    
@app.get('/')
def home():
    return {"message": "Hello, World!"}


@app.get("/about")
def about():
    return {"message": "This is the about page."}

@app.post("/student")
def create_student(student: Student):
        return {
            "message": "student created",
            "name":student.name,
            "age":student.age
            }
