import sqlite3

from fastapi import FastAPI

conn=sqlite3.connect("test1.db")

cursor=conn.cursor()

cursor.execute(''' create table if not exists items2
                    (item_id integer primary key,
                    name text not null,
                    desc text not null
                    )
             ''')  
 

conn.commit()   
cursor.execute(''' insert into items2 (item_id,name,desc)
                     values (?,?,?)''',(1,"movies","doomsday"))

conn.commit()

print("Record added")

cursor.execute(''' select * from items2 ''')

table=cursor.fetchall()

print(table)



