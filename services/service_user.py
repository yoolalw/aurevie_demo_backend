from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.sql.coercions import expect

from schemas.schema_user import CreateUser, ChangePassword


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

            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="User data violates a database constraint")

    def get_users(self):
        qry = text(
            """
            SELECT * FROM users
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

    def update_passord(self, id_user: int, password: ChangePassword):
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
            results_from_delete = self.db.execute(qry_delete, {"id_user": id_user})
            format_results = results_from_delete.rowcount
            if format_results == 0:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The user ID does not exist")
            self.db.commit()
            return {"message": "The user has been deleted"}

        except IntegrityError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
