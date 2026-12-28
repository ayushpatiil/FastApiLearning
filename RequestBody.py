# Request Body + POST API + Pydantic``

# Request Body :- Data jo Client Back end ko Bhejta hai
# example : name , phone number etc
# mostly in json format

#POST request :to create data 

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# @app.post("/create-user")
# def create_user(name: str, age: int):
#     return {
#         "name": name,
#         "age": age
#     }

#Reuest body mai data enter kar sakte hai directly 
#dictinary mai validation nahi hoti 
# @app.post("/create-user")
# def create_user(user:dict):
#     return {
#         "message": "User Created",
#         "data": user
#     }


#DATA validation using Pydantic
#Pydantic mai Validation Hoti HAi
class User(BaseModel):
    name:str
    age:int

@app.post("/create-user")
def create_user(user:User):
    return {
        "message": "User Created",
        "data": user
    }