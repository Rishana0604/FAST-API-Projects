import sqlite3

from fastapi import FastAPI
from pydantic import BaseModel, Field



app=FastAPI()

conn=sqlite3.connect("test1.db",check_same_thread=False)

cursor=conn.cursor()

cursor.execute(''' create table if not exists items3
                    (item_id integer primary key,
                    name text not null,
                    desc text not null
                    )
             ''')  
 

conn.commit()   


class items(BaseModel):
    item_id : int
    name    : str
    desc    : str


@app.post("/create_item")
def create_items(i:items):
    cursor.execute(''' insert into items3 (item_id,name,desc)
                    values (?,?,?)''',(i.item_id,i.name,i.desc))
    conn.commit()

    return{"message":"Items are stored successfully"}

@app.get("/display_items")
def display():
    cursor.execute("select * from items3")

    data=cursor.fetchall()

    return{"table":data}

@app.put("/update_item/{item_id}/{desc}")

def update_item(item_id:int,desc:str):
    #cursor.execute(''' 
                    # update items3 set desc="xxx" where item_id=1
                     
                 #''')

    cursor.execute('''
    update items3 set desc=? where item_id=?''',(desc,item_id))
    conn.commit()
    return{"msg":"Item updated successfully"}

@app.delete("/delete_item/{item_id}")
def delete_item(item_id:int):
    cursor.execute('''
                  Delete from items3 where item_id=?
                   ''',(item_id,))

    conn.commit()
    return{"msg":"Item deleted successfully"}

