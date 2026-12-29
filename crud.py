#CRUD APPLICATION...

from fastapi import FastAPI 
from pydantic import BaseModel 

app = FastAPI()

todos =[]

class Todo(BaseModel): #BaseModel means this class uses Pydantic's validation features.
    id:int
    title:str
    completed:bool

@app.post("/todos")
def create_todo(todo:Todo):#When someone sends data to this API, validate it using the structure defined in the Todo class
    todos.append(todo)
    return {"message":"TODO added", "data":todo}

@app.get("/todos")#get ka kaam is only to show data you created by you POST
def get_todos():
    return todos

@app.get("/todos/{todo_id}")#path parmeter to find particular dataa
def get_todo(todo_id:int):
    for todo in todos:#for every data in list
        if todo.id== todo_id:#todo.id means accessing the id value of a particular TODO object.
            return todo
    return{"error not found"}

@app.put("/todos/{todo_id}")
def update_todo(todo_id:int,updatedd_todo:Todo):
    for index,todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index]= updatedd_todo
            return{
                "message":"Data Updated",
                "data":updated_todo
            }
    return {"error":"Todo not found"}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return{"message":"data deleteed"}
    return{"data not found"}
        


    
 