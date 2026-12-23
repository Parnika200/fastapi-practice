from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app=FastAPI()

class Student(BaseModel):
    name:str
    email:str
    course:str

def db_connection():
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="student_db"
    )
    return connection

@app.get("/")
def home():
    return{
        "message":"home"
    }

@app.get("/check")
def check():
    try:
        connection=db_connection()
        if connection.is_connected():
            connection.close()
            return{
                "status":"success",
                "message":"connected"
            }
    except mysql.connector.Error as error:
         return{
                        "status":"error",
                        "message":str(error)
                    }


@app.post("/students",status_code=201)
def add(data:Student):
    conection=db_connection()
    cursor=conection.cursor()
    q="insert into students(name,email,course) values(%s,%s,%s)"
    cursor.execute(q,(data.name,data.email,data.course))
    id=cursor.lastrowid()
    conection.commit()
    cursor.close()
    
    conection.close()
    return{
        "message":"student added",
        "id":id
    }

