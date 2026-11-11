from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_connection
from schemas.schema_user import CreateUser, ChangePassword, LoginUser
from services.service_user import ServiceUser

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
    return service.update_passord(id_user, password)


@router.delete("/users/{id_user}", status_code=status.HTTP_200_OK)
def delete_user_by_id(id_user: int, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.delete_user(id_user)


@router.post("/auth/login")
def login(login_data: LoginUser, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.login(login_data)
