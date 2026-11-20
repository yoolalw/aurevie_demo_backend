from pydantic import BaseModel, Field


class CreateUser(BaseModel):
    id: int | None = None
    name: str = Field(min_length=1)
    username: str = Field(min_length=1)
    email: str = Field(min_length=1)
    password: str = Field(min_length=1)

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


class LoginUser(BaseModel):
    email: str = Field(min_length=1)
    password: str = Field(min_length=1)


    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "email": "lalw@example.aurevie",
                    "password": "Lalw@123"
                }
            ]
        }
    }


class ChangePassword(BaseModel):
    password: str = Field(min_length=1)
