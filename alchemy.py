from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# Database setup
DATABASE_URL = "sqlite:///./test.db"

# Create engine with connection arguments
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# Session factory for database operations
SessionLocal = sessionmaker(bind=engine)

# Base class for models
Base = declarative_base()


# Table model
class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(Boolean, default=False)


# Create tables in the database
Base.metadata.create_all(bind=engine)

# FastAPI app setup
app = FastAPI()


# Common function to get a DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Test API endpoint
@app.get("/")
def home(db: Session = Depends(get_db)):
    return {"message": "DB connected fine"}