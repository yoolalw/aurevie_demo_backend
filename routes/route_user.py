from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_connection
from schemas.schema_user import CreateUser
from services.service_user import ServiceUser

router = APIRouter(tags=["Users Collection"])

@router.post("/users/new-user")
def create_user(user:CreateUser, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.create_user(user)

@router.get("/users")
def get_users(db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.get_users()

@router.get("/users/{id_user}")
def get_user_by_id(id_user: int, db: Session = Depends(get_connection)):
    service = ServiceUser(db)
    return service.get_users_by_id(id_user)
