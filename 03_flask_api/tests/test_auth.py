"""
LEARN: Writing API tests with pytest-flask
============================================
Each test function tests one specific behaviour of an endpoint.
Good test names describe exactly what they test:
  test_<what>_<condition>_<expected_result>

Use client.post() / client.get() to make requests.
Use response.get_json() to read the JSON response body.
Use response.status_code to check the HTTP status.
"""

import hashlib
import pytest


class TestRegister:
    """Tests for POST /api/auth/register"""

    def test_register_success(self, client, mocker):
        """A valid registration request returns 201 with the username."""
        # TODO 1: Mock get_db_connection so no real DB is needed,
        #         then POST valid registration data and assert:
        #           - status_code == 201
        #           - response JSON contains "username" or "message"
        #
        # HINT:
        #   mock_conn = mocker.MagicMock()
        #   mock_cursor = mocker.MagicMock()
        #   mock_conn.cursor.return_value = mock_cursor
        #   mocker.patch("routes.auth.get_db_connection", return_value=mock_conn)
        #
        #   response = client.post("/api/auth/register", json={
        #       "username": "newuser",
        #       "email": "new@example.com",
        #       "password": "password123"
        #   })
        #   assert response.status_code == 201
        pass

    def test_register_missing_username(self, client, mocker):
        """A request missing 'username' returns 400."""
        # TODO 2: POST with missing username field, assert 400
        # HINT: No DB mock needed — validation should fail before DB call.
        #   response = client.post("/api/auth/register", json={
        #       "email": "new@example.com", "password": "password123"
        #   })
        #   assert response.status_code == 400
        pass

    def test_register_missing_email(self, client):
        """A request missing 'email' returns 400."""
        # TODO 3: POST with missing email field, assert 400
        pass

    def test_register_missing_password(self, client):
        """A request missing 'password' returns 400."""
        # TODO 4: POST with missing password field, assert 400
        pass

    def test_register_empty_body(self, client):
        """A request with no JSON body returns 400."""
        # TODO 5: POST with no body (or empty dict), assert 400
        # HINT: client.post("/api/auth/register", json={})
        pass


class TestLogin:
    """Tests for POST /api/auth/login"""

    def test_login_success(self, client, mocker):
        """Valid credentials return 200 and an access_token."""
        # TODO 6: Mock the DB to return a user row with a known password hash,
        #         POST login credentials, and assert:
        #           - status_code == 200
        #           - response JSON contains "access_token"
        #
        # HINT:
        #   mock_conn = mocker.MagicMock()
        #   mock_cursor = mocker.MagicMock()
        #   mock_conn.cursor.return_value = mock_cursor
        #   mocker.patch("routes.auth.get_db_connection", return_value=mock_conn)
        #
        #   password = "secret123"
        #   password_hash = hashlib.sha256(password.encode()).hexdigest()
        #   mock_cursor.fetchone.return_value = (1, "alice", password_hash)
        #
        #   response = client.post("/api/auth/login", json={
        #       "username": "alice", "password": password
        #   })
        #   assert response.status_code == 200
        #   assert "access_token" in response.get_json()
        pass

    def test_login_invalid_password(self, client, mocker):
        """Wrong password returns 401."""
        # TODO 7: Mock DB to return a user, but POST with wrong password.
        #         Assert status_code == 401.
        # HINT: Set the mock to return a real hash, but send a different password.
        pass

    def test_login_user_not_found(self, client, mocker):
        """Unknown username returns 401."""
        # TODO 8: Mock DB cursor.fetchone() to return None (user not found).
        #         Assert status_code == 401.
        # HINT: mock_cursor.fetchone.return_value = None
        pass

    def test_login_missing_fields(self, client):
        """Request missing username or password returns 400."""
        # TODO 9: POST with only one of the required fields, assert 400.
        pass
