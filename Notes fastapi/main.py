from fastapi import FastAPI, HTTPException, Path, status
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

users = {
     5 : {
         "name": "mona",
         "age": 45
     }
}

class user(BaseModel):
    name: str
    age: int

class userupdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None


@app.get("/")
def root():
    return {"message": "smd gpt for making me do it all over again"}

@app.get("/users/{user_id}")
def get_user(user_id:int = Path(..., description="id please")):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="user not found")
    
    return users[user_id]

@app.post("/users/{user_id}", status_code=status.HTTP_201_CREATED)
def create_user(user_id:int, user:user):
    if user_id in users:
        raise HTTPException(status_code=409, detail="user already exists")
    
    users[user_id] = user.model_dump()
    return user

@app.put("/users/{user_id}")
def update_user(user_id:int, user:userupdate):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="user not found")
    
    current_user = users[user_id]

    if user.name is not None:
        current_user["name"] = user.name
    if user.age is not None:
        current_user["age"] = user.age

    return current_user

@app.delete("/users/{user_id}")
def delete_user(user_id:int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="user not found")
    deleted_user = users.pop(user_id)
    return {"message": "user have been vanished", "deleted_user": deleted_user}



