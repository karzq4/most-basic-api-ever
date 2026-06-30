from fastapi import FastAPI,Path,Query,HTTPException,status
from typing import Optional
from db import Userdb,engine
from sqlalchemy.orm import sessionmaker
from schemas import User, UserUpdate, LogIn
from fastapi.middleware.cors import CORSMiddleware

Session = sessionmaker(bind=engine)


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_methods = ["*"],
    allow_headers = ["*"],
)


@app.post("/create-user")
def create(user_data:User):
    session = Session()


    new_user = Userdb(name = user_data.name, surname = user_data.surname, email = user_data.email, password = user_data.password )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    session.close()
    return f"user created!"

    
    
@app.post("/log-in")
def LogIn(user_data:LogIn):
    session = Session()

    user = session.query(Userdb).filter(Userdb.email == user_data.email).first()
    if not user or user.password != user_data.password:
        session.close()
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="E-Mail or Password is wrong.")

    session.close()
    return {"message": f"Welcome back {user.name}.",
            "is_admin" : user.is_admin
            }


@app.get("/get-user-by-id/{user_id}")
def get_by_id(user_id:int = Path(description="The ID of the user you want to get")):
    session = Session()
    user = session.query(Userdb).filter(Userdb.id == user_id).first()
    session.close()
    return f"{user}"




@app.put("/user-update-by-id/{user_id}")
def update_user(user_id:int ,user_data:UserUpdate):
    session = Session()
    user = session.query(Userdb).filter(Userdb.id == user_id).first()

    update_data = user_data.dict(exclude_unset=True)
    if not user:
        session.close()
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="ID not found.")

    for key ,value in update_data.items():
        setattr(user, key, value)


    session.commit()
    session.refresh(user)
    session.close()
    return f"user updated!"




@app.delete("/delete-by-id/{user_id}")
def delete_by_id(user_id: int):
    session = Session()
    user = session.query(Userdb).filter(Userdb.id == user_id).first()

    if not user:
        session.close()
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="ID not found.")
    
    
    session.delete(user)
    session.commit()
    session.close()
    return f"succesfully deleted!"




