from unittest.mock import Mock, patch

from services.service_user import ServiceUser


class TestUnitServiceUser:
    @patch("passlib.context.CryptContext.hash")
    def test_create_new_user(self, mock_hash):
        db = Mock()
        new_user = Mock()
        service = ServiceUser(db)
        mock_hash.return_value = "hashed_password_123"

        db.execute.side_effect = [
            Mock(fetchone=Mock(return_value=None)),
            Mock(mappings=Mock(return_value=Mock(first=Mock(return_value={
                "id": 1,
                "name": "Test",
                "username": "test_new_user",
                "email": "testeaaaa@email.com"
            }))))
        ]

        new_user.name = "Test"
        new_user.username = "test_new_user"
        new_user.email = "tester@email.com"
        new_user.password = "Tester@123"

        result_called = service.create_user(new_user)
        assert result_called["id"] == 1
        assert result_called["name"] == "Test"
        assert result_called["username"] == "test_new_user"
        assert result_called["email"] == "tester@email.com"

        assert db.execute.call_count == 2
        db.commit.assert_called_once()
