from fastapi import APIRouter

from schemas.schema_user import CreateUser
from services.service_user import ServiceUser

router = APIRouter(tags=["Users Collection"])
service = ServiceUser()


@router.post("/users/new-user")
def create_new_user(user: CreateUser):
    return service.create_user(user)


@router.get("/users")
def get_users():
    return service.get_users()


@router.get("/users/{id_user}")
def get_user_by_id(id_user: int):
    return service.get_users_by_id(id_user)


@router.put("/users/{id_user}")
def put_new_data_in_user(id_user: int, user: CreateUser):
    return service.put_new_data_in_user(id_user, user)


@router.delete("/users/{id_user}")
def delete_user(id_user: int):
    return service.delete_user(id_user)
