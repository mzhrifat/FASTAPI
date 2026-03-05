from fastapi import FastAPI
from pydantic import BaseModel,HttpUrl

app=FastAPI()
#define request body schema

class Course(BaseModel):
    name:str
    instructor:str
    duration:float
    website:HttpUrl

#make input
@app.post("/post")
def Create_post(post:Course):
    return{"data":post}


"""
@app.get("/course")
def aiquest():
    return{"Django":"API"}


@app.get("/")
def studymart():
    return{"Django":"Backend development"}

@app.get("/django/api")
def ABC():
    return{"Basic":"Typical Course"}
"""


