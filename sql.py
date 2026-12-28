import sqlite3

conn=sqlite3.connect("test.db")

cursor=conn.cursor()

cursor.execute(''' create table if not exists items
                    (item_id integer,
                    name text not null,
                    desc text not null
                    )
             ''')  
 

conn.commit()   
cursor.execute(''' insert into items (item_id,name,desc)
                     values (1,"book","harrypotter")
 ''')

conn.commit()

print("record successfully added to the table")

cursor.execute(''' select * from items

''')
table=cursor.fetchall()

print(table)