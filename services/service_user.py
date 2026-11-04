import random
from fastapi import HTTPException, status
from random import randint
from schemas.schema_user import users

from schemas.schema_user import CreateUser


class ServiceUser:
    def randint(min=0, max=100):
        a = random.randint(min, max)
        return a

    def create_user(self, user: CreateUser):
        try:
            user.id = randint(1, 100)
            users.append(user)
            return {"user": user}
        except ValueError as e:
            raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=str(e))

    def get_users(self):
        return users

    def get_users_by_id(self, id_user: int):
        try:
            for u in users:
                if id_user == u.id:
                    return u
            return {"The ID doesnt exists"}
        except Exception as e:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail=str(e))

    def put_new_data_in_user(self, id_user: int, new_user: CreateUser):
        try:
            ind = None
            for i, u in enumerate(users):
                if u.id == id_user:
                    ind = i
                    break
            if ind is not None:
                users[ind] = new_user
                users[ind].id = id_user
                return {"user": new_user, "message": "The user has been updated"}
            return {"message": "The user doesnt exists"}
        except ValueError as e:
            raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=str(e))
        except Exception as e:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail=str(e))

    def delete_user(self, id_user: int):
        try:
            for u in users:
                if u.id == id_user:
                    users.remove(u)
                    return {"message": "The user has been deleted"}
                else:
                    return {"message": "The user doesnt exists"}
        except Exception as e:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail=str(e))
