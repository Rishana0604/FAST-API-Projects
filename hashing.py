from passlib.context import CryptContext


#create a password hashing configuration

pwd_context= CryptContext(

    schemes=["bcrypt"],  #use bcrypt algorithm for password hashing
    deprecated="auto"    #automaticaally identify outdated hashing algorithm
)


password="12345"

hashed_password=pwd_context.hash(password)

print(hashed_password)

#verify password

result=pwd_context.verify(password,hashed_password)

print("Password Match:",result)