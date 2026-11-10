from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from sqlalchemy.orm import Session

from schemas.schema_user import CreateUser


class ServiceUser:

    def __init__(self, db: Session):
        self.db = db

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
        params_for_insert_new_user = {
            "name": new_user.name,
            "username": new_user.username,
            "email": new_user.email,
            "password": new_user.password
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

            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User data violates a database constraint")

    def get_users(self):
        qry = text(
            """
            SELECT * FROM users
            """
        )
        result = self.db.execute(qry)
        return result.mappings().all()

    def get_users_by_id(self, id_user: int):
        pass

    def put_new_data_in_user(self, id_user: int, new_user: CreateUser):
        pass

    def delete_user(self, id_user: int):
        pass
