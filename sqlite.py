#sql lite data base is light weight database that store data in form of file

import sqlite3
from fastapi import FastAPI


app = FastAPI()

conn= sqlite3.connect("test.db",check_same_thread=False)#DB open

cursor = conn.cursor()#sql run


#query run
cursor.execute("""
CREATE TABLE IF NOT EXISTS todos(
            id INTEGER PRIMARY KEY,
            title TEXT,
            completed TEXT
)
""")

conn.commit()#query ko db mai save

@app.get("/")
def home():
    return{
        "message": "sqllite connected fine"
    }