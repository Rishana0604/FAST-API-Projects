import sqlite3
from fastapi import FastAPI
from passlib.context import CryptContext

app=FastAPI()

pwd_context=CryptContext(

schemes=["bcrypt"],
deprecated="auto"
)

conn=sqlite3.connect("test2.db",check_same_thread=False)

cursor=conn.cursor()

cursor.execute('''
             create table if not exists users (
             id integer primary key autoincrement,
             username text unique,
             password text
             )
''')

conn.commit()


@app.post("/register")
def register(username:str,password:str):

    hashed_pswd=pwd_context.hash(password)

    cursor.execute('''
                    insert into users (username,password)
                    values(?,?)''',(username,hashed_pswd)
    )
    conn.commit()

    return{"message":"User registerd successfully"}


@app.post("/login")
def login(username:str,password:str):
    cursor.execute("select * from users where username=?",(username,))

    user=cursor.fetchone()

    if user and pwd_context.verify(password,user[2]):
        return{"message":"Login suuccessfully"}

    return {"message","Invalid username or password"}