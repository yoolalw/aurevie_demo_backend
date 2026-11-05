from pydantic import BaseModel


class CreateUser(BaseModel):
    id: int | None = None
    name: str
    username: str
    email: str
    password: str


    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Lalw",
                    "username": "lalw.w",
                    "email": "lalw@example.aurevie",
                    "password": "Lalw@123"
                }
            ]
        }
    }

    class Config:
        orm_mode = True

users = []
