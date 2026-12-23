from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app=FastAPI()

@app.get("/")
def home():
    return{
        "message":"home"
    }