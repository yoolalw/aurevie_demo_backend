import base64
import datetime

import hashlib
import os

from dotenv import load_dotenv
from fastapi import HTTPException, status
from fastapi.params import Depends
from jose import jwt, JWTError
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext
from sqlalchemy.sql.annotation import Annotated

from schemas.schema_user import CreateUser, ChangePassword, LoginUser
import secrets

load_dotenv()
print(secrets.token_urlsafe(32))

class JWTService:
    ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",
                                            30)  # determine the time expiration of the token
    pass


class ServiceUser:
    jwt_service = JWTService()

    SECRET_KEY = os.getenv("SECRET_KEY")  # os.getenv take all variables created on .env
    ALGORITHM = os.getenv("ALGORITHM", "HS256")  # determine the type of hash
    ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",
    oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")
    bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    if not SECRET_KEY:
        raise RuntimeError("no secret key")

    def __init__(self, db: Session):
        self.db = db
        self.bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        self.oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")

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
            payload = jwt.decode(token, self.SECRET_KEY, algorithms=[self.ALGORITHM])
            email: str = payload.get("email")
            id_user: str = payload.get("id")
            if email is None or id_user is None:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user")
            return {"id_user": id_user, "email": email}

        except JWTError:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate the JWT token.")

    def create_user(self, new_user: CreateUser):
        qry_insert = text("""
            INSERT INTO users (name, username, email, password) 
            VALUES (:name, :username, :email, :password)
            RETURNING *
            """)
        qry_find_email = text("""
            SELECT email
            FROM users
            WHERE email = :email
        """)

        qry_find_username = text("""
            SELECT username
            FROM users
            WHERE username = :username
        """)
        hashed_password = self.hash_password(
            new_user.password)  # Pass the function in the convertor and transform in a variable
        params_for_insert_new_user = {
            "name": new_user.name,
            "username": new_user.username,
            "email": new_user.email,
            "password": hashed_password  # Now, call the variable after the convertor
        }

        params_for_check_email = {
            "email": new_user.email
        }

        params_for_check_username = {
            "username": new_user.username
        }
        try:
            result_check_email = self.db.execute(qry_find_email, params_for_check_email)
            email_from_db = result_check_email.scalar()
            if email_from_db is not None:
                raise HTTPException(status_code=400, detail="This email is already in use")

            result_check_username = self.db.execute(qry_find_username, params_for_check_username)
            username_from_db = result_check_username.scalar()

            if username_from_db is not None:
                raise HTTPException(status_code=400, detail="This username is already in use")

            result_insert_new_user = self.db.execute(qry_insert, params_for_insert_new_user)

            result_insert_mapped = result_insert_new_user.mappings().first()
            self.db.commit()
            return result_insert_mapped


        except IntegrityError as e:
            self.db.rollback()

            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="User data violates a database constraint")

    def get_users(self):
        qry = text(
            """
            SELECT name, username, email FROM users
            """
        )
        result = self.db.execute(qry)
        return result.mappings().all()

    def get_users_by_id(self, id_user: int):
        qry = text(
            """
            SELECT name, username, email
            FROM users
            WHERE id = :id_user    
            """
        )
        try:
            results_from_query = self.db.execute(qry, {"id_user": id_user})

            mapped_result = results_from_query.mappings().first()
            if mapped_result is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The user ID does not exists")
            return mapped_result

        except IntegrityError as e:
            self.db.rollback()
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def update_password(self, id_user: int, password: ChangePassword):
        qry_update = text(
            """
            UPDATE users
            SET password = :password
            WHERE id = :id_user
            """
        )
        params = {
            "id_user": id_user,
            "password": password.password

        }
        try:
            results_qry = self.db.execute(qry_update, params)
            format_results = results_qry.rowcount
            if format_results == 0:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The user ID does not exist")
            self.db.commit()
            return {"message": "The password has been changed"}

        except IntegrityError as e:
            self.db.rollback()
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def delete_user(self, id_user: int):
        qry_delete = text(
            """
            DELETE FROM users
            WHERE id = :id_user
            """
        )
        try:
            results_from_delete = self.db.execute(qry_delete, {"id_user": id_user}).mappings().first()

            if results_from_delete is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The user ID does not exist")
            self.db.commit()
            return {"message": "The user has been deleted"}

        except IntegrityError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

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
                "id": str(user_from_db["id"]),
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
