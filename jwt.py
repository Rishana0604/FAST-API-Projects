from jose import jwt

SECRET_KEY="LifeIsBeautiful"

ALGORITHM="HS256"


# User Information

data={
    "username":"Rishana"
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