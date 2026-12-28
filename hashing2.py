from passlib.context import CryptContext


pwd_context= CryptContext(

    schemes=["bcrypt"],  #use bcrypt algorithm for password hashing
    deprecated="auto"    #automaticaally identify outdated hashing algorithm
)


database_password=input("Enter password to database:")

hashed_password_db=pwd_context.hash(database_password)

print("hashed password is:",hashed_password_db)

user_entered_password= input("Enter password by user:")

result=pwd_context.verify(user_entered_password,hashed_password_db)

print("password match:",result)
