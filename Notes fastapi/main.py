from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, Column, Integer, String , ForeignKey
from sqlalchemy.orm import sessionmaker, session
from sqlalchemy.ext.declarative import declarative_base

from typing import Optional, List
from pydantic import BaseModel

app = FastAPI(title="Notes")

#database
engine =  create_engine("sqlite:///Notes.db", connect_args={"check_same_thread": False})
sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))

Base.metadata.create_all(bind=engine)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

#pydantic models
class CreateUser(BaseModel):
    name: str

class userresponse(BaseModel):
    id: int
    name: str

class CreateTable(BaseModel):
    title: str
    content: str

class Notesresponse(BaseModel):
    id: int
    title: str
    content: str
    user_id: int

    class Config:
        orm_mode = True

@app.get("/")
def root():
    return({"message": "Notes app"})

@app.post("/users")
def create_user(user:CreateUser, db:session = Depends(get_db)):
    db_user = User(name = user.name)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users/{user_id}", response_model=userresponse)
def get_user(user_id:int, db:session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    return user

@app.delete("/users/{user_id}")
def delete_user(user_id:int, db:session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    db.delete(user)
    db.commit()
    return {"message": "User has been deleted", "deleted_user": user}

def create_notes(db:session, note:CreateTable, user_id:int):
    new_notes = Note(**note.model_dump(), user_id= user_id)
    db.add(new_notes)
    db.commit()
    db.refresh(new_notes)
    return new_notes


@app.post("/user/{user_id}/notes")
def create_user_notes(user_id:int, note:CreateTable, db:session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    
    return create_notes(db, note, user_id)

@app.get("/user/{user_id}/notes", response_model=list[Notesresponse])
def get_user_notes(user_id:int, db:session = Depends(get_db)):
    return db.query(Note).filter(Note.user_id == user_id).all()

@app.delete("/user/{user_id}/notes/{note_id}")
def delete_user_notes(user_id:int, note_id:int, db:session = Depends(get_db)):
    note = db.query(Note).filter(Note.id ==note_id, Note.user_id == user_id).first()

    if not note:
         raise HTTPException(status_code=404, detail="note not found")
    
    db.delete(note)
    db.commit()
    return {"message": "Note has been deleted", "deleted_note": note}





