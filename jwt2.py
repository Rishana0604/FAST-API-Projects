# Here we are using .env file to store our secret key and algorithm


from jose import jwt

from dotenv import load_dotenv

import os    # To access the env file


#To load the environmental variables

load_dotenv()

SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")


# User Information

data={
    "username":"Aswanth"
}


# generate jwt token
token=jwt.encode(
    data,
    SECRET_KEY,
    algorithm=ALGORITHM
)

print("JWT Token:", token)


#deccode jwt token

deccoded_data=jwt.decode(
    token,
    SECRET_KEY,
    algorithms=ALGORITHM
)
print("decoded data",deccoded_data)