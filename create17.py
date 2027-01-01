from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# Database setup
DATABASE_URL = "sqlite:///./create.db"
#DATABASE_URL is Variable , stores connection url
# - sqlite = We are using SQLite database.
# - test.db = Database file name.
# - ./ = Current project directory.


#-------------------------------------------------------
#here we are creating engine to manage communication with data base
#create_engine is a built in function that Connects Python to the database
#connect_args={"check_same_thread": False} additonal setting by default true hai we make it false so Don't restrict the database connection to only the thread that created it
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# Session factory for database operations
SessionLocal = sessionmaker(bind=engine)
#sessionlocal is varable , function inside it helps to produce database session.




#declarative_base() allows us to use SQL ORM models in class(Todo) by inheritaion, Base is Just a Variable.
Base = declarative_base()


#__tablename__ is a fixed SQLAlchemy syntax
class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(Boolean, default=False)


#This line is responsible for creating database tables.Contains information about all database models that inherit from Base.
Base.metadata.create_all(bind=engine)

# FastAPI app setup
app = FastAPI()



#We are creating a function named get_db.Its purpose is to provide a database session whenever an API needs one.
# yield db temporarily provides the database session to whoever requested it.

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/todos")
def create_todo(title:str, db :Session= Depends(get_db)):
    todo = Todo(title=title, completed =False)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message": "Todo Created",
        "data": todo
    }

#read all dataa


@app.get("/todos")
def get_todos(db:Session= Depends(get_db)):
    todos =db.query(Todo).all()

    return{
        "Total":len(todos),
        "data":todos
    }

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int, db:Session=Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id== todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

#update
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int ,title:str,db:Session=Depends(get_db)):
    todo= db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not Found")

    todo.title= title

    db.commit()
    db.refresh(todo)

    return {
        "message": "todo updated",
        "data":todo

    }

#delete

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db :Session=Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id== todo_id).first()

    if not todo:
          raise HTTPException(status_code=404, detail="Todo not Found")

    db.delete(todo)
    db.commit()    

    return {
        "message":"todo delete"
    }