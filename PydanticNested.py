# pydantic model is schmea structure that defines the format of data

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# class User(BaseModel):
#     name : str
#     age : int
#     email : str

# @app.post("/create-user")
# def create_user(user:User):
#     return{
#         "message":"User Created",
#         "data": user
#     }

#nested loops 

class Address(BaseModel):
    city:str
    pincode:int

class User(BaseModel):
    name:str
    age:int
    address:Address

@app.post("/create_user")
def create_user(user:User):
    return  user


#oral ques: wht is pydantic , base model, schema,how to validate it , what is nested model 