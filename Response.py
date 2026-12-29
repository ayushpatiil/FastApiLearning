#Response Model

#response model is a model in which we only show necessary data to client and hide the data which we dont want to show

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name :str
    age:int
    password: str

class UserResponse(BaseModel):
    name: str
    age:int


@app.get("/user", response_model=UserResponse)
def get_user():
    return{
        "name":"ayush",
        "age":22,
        "password":"123456"
    }

