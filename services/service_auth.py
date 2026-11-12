import base64
import datetime
import hashlib
import os
from typing import Annotated

from dotenv import load_dotenv
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from passlib.context import CryptContext
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from schemas.schema_user import LoginUser
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")  # os.getenv take all variables created on .env
ALGORITHM = os.getenv("ALGORITHM", "HS256")  # determine the type of hash
ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30)  # determine the time expiration of the token
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")

if not SECRET_KEY:
    raise RuntimeError("no secret key")


# -> Return and verify the bytes size of the password, after all, decode to utf-8 to be accepted in bcrypt format
def hash_password(self, password: str) -> str:
    password_bytes = hashlib.sha256(password.encode("utf-8")).digest()
    password_encoded = base64.b64encode(password_bytes).decode("utf-8")
    return self.bcrypt_context.hash(password_encoded)


# -> Created to verify and compare the password receive and the existent password, this method is for login route
def verify_password(self, password: str, hashed_password: str):
    password_bytes = hashlib.sha256(password.encode(
        "utf-8")).digest()  # The digest is basically the function that verify the size of the password
    password_encoded = base64.b64encode(password_bytes).decode("utf-8")
    return self.bcrypt_context.verify(password_encoded,
                                      hashed_password)  # Compare and verify if the passwords matches


def create_access_token(self, data: dict):
    to_encode = data.copy()
    expire = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(
        minutes=int(self.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, self.SECRET_KEY, algorithm=self.ALGORITHM)
    return encoded_jwt


def validate_token(self, token: Annotated[str, Depends(oauth2_bearer)]):
    try:
        payload = jwt.decode(token, self.SECRET_KEY, algorithms=self.ALGORITHM)
        email: str = payload.get("email")
        id_user: str = payload.get("id")
        if email is None or id_user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user")
        return {"id_user": id_user, "email": email}

    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate the JWT token.")


def login(self, login_data: LoginUser):
    qry_login = text(
        """
        SELECT id, name, username, email, password
        FROM users
        WHERE email = :email
        """
    )
    param_for_login = {
        "email": login_data.email
    }

    try:
        result_login = self.db.execute(qry_login, param_for_login)
        user_from_db = result_login.mappings().first()
        if user_from_db is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
        password_is_valid = self.verify_password(login_data.password, user_from_db["password"])
        if not password_is_valid:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

        access_token = self.create_access_token(data={
            "sub": str(user_from_db["id"]),
            "email": user_from_db["email"]
        })

        return {
            "message": "Login successful",
            "user": {
                "id": user_from_db["id"],
                "name": user_from_db["name"],
                "username": user_from_db["username"],
                "email": user_from_db["email"],
                "access_token": access_token,
                "token_type": "Bearer"
            }
        }

    except IntegrityError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
