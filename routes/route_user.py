from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.orm import Session
from typing import Annotated, List

from database import get_connection
from schemas.schema_user import CreateUser, ChangePassword, LoginUser
from services.service_user import ServiceUser

router = APIRouter(tags=["Users Collection"])

oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")


def get_current_user(db: Session = Depends(get_connection), token: str = Depends(oauth2_bearer)):
    service = ServiceUser(db)
    return service.validate_token(token)


@router.get("/aaaa")
def aaaa(user:Annotated[dict, Depends(get_current_user)]):
    return {"user": user}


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
def change_user_password(id_user: int, password: ChangePassword, db: Session = Depends(get_connection), token: str = Depends(oauth2_bearer)):
    service = ServiceUser(db)
    service.validate_token(token)
    return service.update_password(id_user, password)


@router.delete("/users/{id_user}", status_code=status.HTTP_200_OK)
def delete_user_by_id(id_user: int, db: Session = Depends(get_connection), token: str = Depends(oauth2_bearer)):
    service = ServiceUser(db)
    service.validate_token(token)
    return service.delete_user(id_user)


@router.post("/auth/login")
def login(login_data: LoginUser, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.login(login_data)
