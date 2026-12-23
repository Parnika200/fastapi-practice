from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app=FastAPI()

class Student(BaseModel):
    name:str
    email:str
    course:str

class StudentUpdate(BaseModel):
    name :str | None=None
    email :str | None=None
    course :str | None=None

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
    id=cursor.lastrowid
    conection.commit()
    cursor.close()
    
    conection.close()
    return{
        "message":"student added",
        "id":id
    }


@app.get("/students")
def read():
    connection=db_connection()
    cursor=connection.cursor()
    q="select * from students"
    cursor.execute(q)
    res=cursor.fetchall()
    cursor.close()
    connection.close()
    return{
        "data":res
    }


@app.get("/students/{s_id}")
def get_one(s_id:int):
    con=db_connection()
    cursor=con.cursor()
    q="select * from students where id=%s"
    cursor.execute(q,(s_id,))
    res=cursor.fetchone()
    if res:
        return{
            "message":"student found",
            "data":res
        }
    else:
         return{
                    "message":"student not found",
                   
                }

@app.put("/students")
def update(id:int,name:str,email:str,course:str):
    con=db_connection()
    cursor=con.cursor()
    q="select * from students where id=%s"
    cursor.execute(q,(id,))
    res=cursor.fetchone()
    if res:
        q="update students set name=%s,email=%s,course=%s where id=%s"
        cursor.execute(q,(name,email,course,id))
        con.commit()
        cursor.close()
        con.close()
        return{
            "message":"record updated"
        }
    else:
        return{
            "message":" student not found"
        }

@app.patch("/students")
def patch_student(data:StudentUpdate):
    con=db_connection()
    cursor=con.cursor()
    q="select * from students where id=%s"
    cursor.execute(q,(data.id,))
    res=cursor.fetchone()
    if res:
        q="update students set name=coalesce(%s,name),email=coalesce(%s,email),course=coalesce(%s,course) where id=%s"
        cursor.execute(q,(data.name,data.email,data.course,data.id))
        con.commit()
        cursor.close()
        con.close()
        return{
            "message":"record updated"
        }
    else:
        cursor.close()
        con.close()
        return{
            "message":"student not found"
        }

@app.delete("/delete/{id}")
def delete(id:int):
    con=db_connection()
    cursor=con.cursor()
    q="select * from students where id=%s"
    cursor.execute(q,(id,))
    res=cursor.fetchone()
    if res:
        q="delete from students where id=%s"
        cursor.execute(q,(id,))
        con.commit()
        cursor.close()
        con.close()
        
        return {
            "message":"student deleted"
        }
    else:
        return {
                    "message":"id not found"
                }


