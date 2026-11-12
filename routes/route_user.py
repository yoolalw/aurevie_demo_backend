from fastapi import APIRouter, Depends, status, HTTPException

from sqlalchemy.orm import Session
from typing import Annotated
from services.service_auth import validate_token
from database import get_connection
from schemas.schema_user import CreateUser, ChangePassword, LoginUser
from services.service_user import ServiceUser

user_dependency = Annotated[dict, Depends(validate_token)]
router = APIRouter(tags=["Users Collection"])


@router.post("/users/new-user", status_code=status.HTTP_201_CREATED)
def create_user(user: CreateUser, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.create_user(user)


@router.get("/users", status_code=status.HTTP_200_OK)
def get_users(db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.get_users()


@router.get("/users/{id_user}", status_code=status.HTTP_200_OK)
def get_user_by_id(id_user: int, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.get_users_by_id(id_user)


@router.patch("/users/{id_user}", status_code=status.HTTP_200_OK)
def change_user_password(id_user: int, password: ChangePassword, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.update_password(id_user, password)


@router.get("/aaaa")
def aaaa(user: user_dependency):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate the user")
    return {"user": user}


@router.delete("/users/{id_user}", status_code=status.HTTP_200_OK)
def delete_user_by_id(id_user: int, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.delete_user(id_user)


@router.post("/auth/login")
def login(login_data: LoginUser, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.login(login_data)
