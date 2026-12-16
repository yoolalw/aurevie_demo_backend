from unittest.mock import Mock

import allure

import pytest

from schemas.schema_user import CreateUser, LoginUser, ChangePassword
from services.service_user import ServiceUser


class TestUserService:
    def setup_method(self):
        self.db = Mock()
        self.service = ServiceUser(self.db)

    @allure.title("Testing Get All Users")
    @allure.description("Get all users displayed in system")
    def test_get_all_users_in_system(self):
        self.db.execute.return_value.mappings.return_value.all.return_value = [
            {
                "name": "Lalw",
                "username": "lalw.w",
                "email": "lalw@aurevie.com"
            },
            {
                "name": "Tester",
                "username": "tes.ter",
                "email": "tester@aurevie.com"
            }
        ]

        results = self.service.get_users()
        self.db.execute.assert_called_once()

    @allure.title("Testing Get User By Id")
    @allure.description("Get one user by they ID")
    def test_get_user_by_id(self):
        self.db.execute.return_value.mappings.return_value.first.return_value = [
            {
                "name": "Lalw",
                "username": "lalw.w",
                "email": "lalw@aurevie.com"
            }
        ]

        results = self.service.get_users_by_id(1)
        self.db.execute.assert_called_once()

    @allure.title("Testing Delete User")
    @allure.description("Deleting one user by they ID")
    def test_delete_user(self):
        self.db.execute.return_value.mappings.return_value.first.return_value = {"message": "The user has been deleted"}

        results = self.service.delete_user(1)
        assert results["message"] == "The user has been deleted"

        self.db.execute.assert_called_once()
        self.db.commit.assert_called_once()

    @allure.title("Testing Create User -> {name}")
    @allure.description("Verifying if the creation of users and then passwords has been hashed")
    @pytest.mark.parametrize("email, name, password, username", [
        ("lalw@email.com", "Lalw", "sh2tB2tch2ssF@c8", "la_law"),
        ("tester@email.com", "tester", "D9NtD0T54T", "tes_ter"),
        ("user@email.com", "user", "P2L34S3SHUt28p^", "user_123")
    ])
    def test_create_user(self, email, name, password, username):
        password_hashed = self.service.hash_password(password=password)
        self.db.execute.return_value.scalar.return_value = None
        self.db.execute.return_value.scalar.return_value = None
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "name": name,
            "username": username,
            "email": email,
            "password": password_hashed
        }
        results = self.service.create_user(
            new_user=CreateUser(name=name, username=username, email=email, password=password))
        self.db.execute.assert_called()
        self.db.commit.assert_called_once()

    @allure.title("Testing Login")
    @allure.description("Doing login in system")
    def test_login(self):
        password = self.service.hash_password("password")
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "id": 1,
            "name": "Tester",
            "username": "tester_123",
            "email": "tester@email.com",
            "password": password
        }
        results = self.service.login(login_data=LoginUser(email="tester@email.com", password="password"))
        print(results)
        assert results["user"]["access_token"]
        assert results["user"]["token_type"] == "Bearer"
        self.db.execute.assert_called_once()

    @allure.title("Testing Update Password")
    def test_update_password(self):
        self.db.execute.return_value.rowcount.return_value = 1
        results = self.service.update_password(id_user=1, password=ChangePassword(password="password@Tst1234"))
        self.db.execute.assert_called_once()
        self.db.commit.assert_called_once()
        assert results["message"] == "The password has been changed"

    @allure.title("Testing Hash Password")
    def test_hash_password(self):
        password = 'PassW0R9'
        hashed_password = self.service.hash_password(password)
        assert password != hashed_password
        print(password, "  ", hashed_password)

    @allure.title("Testing Verify Password")
    def test_verify_password(self):
        password = 'PassW0R9'
        hashed_password = self.service.hash_password(password)
        assert self.service.verify_password(password=password, hashed_password=hashed_password) is True

    @allure.title("Create Access Token")
    def test_create_access_token(self):
        jwt_service = self.service.jwt_service = Mock()
        jwt_service.ACCESS_TOKEN_EXPIRE_MINUTES.return_value = 0.001



        self.service.create_access_token(data={"id": "1", "email": "tester@email.com"})
