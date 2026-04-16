"""
LEARN: pytest fixtures
========================
Fixtures are functions that set up test prerequisites and are automatically
injected into test functions by name.

  @pytest.fixture
  def my_fixture():
      return "some value"

  def test_something(my_fixture):
      assert my_fixture == "some value"

The fixtures in this file are used by all test files in the tests/ directory.
pytest discovers conftest.py automatically — no import needed.
"""

import pytest

from app import create_app


@pytest.fixture
def app():
    """Create a test Flask application with an in-memory test configuration.

    We override the DB connection so tests do not touch the real database.
    Tests that need DB access should mock get_db_connection (see individual test files).
    """
    test_config = {
        "TESTING": True,
        "JWT_SECRET_KEY": "test-jwt-secret-key",
        # Disable CSRF and other checks that interfere with testing
        "JWT_ALGORITHM": "HS256",
    }
    app = create_app(test_config)
    yield app


@pytest.fixture
def client(app):
    """Return a Flask test client.

    The test client lets you make HTTP requests to your app without
    starting a real server.
    """
    return app.test_client()


@pytest.fixture
def auth_headers(client, mocker):
    """Return Authorization headers for a pre-authenticated test user.

    This fixture registers a test user and logs in, then returns
    the JWT auth headers to use in subsequent requests.

    LEARN: By using this fixture, tests that need authentication can
    simply declare auth_headers as a parameter — they do not need to
    repeat the login flow themselves.

    Note: 'mocker' is provided by pytest-mock (pip install pytest-mock).
    We use it to mock the database so registration works without a real DB.
    """
    # Mock the database connection for registration + login
    mock_conn = mocker.MagicMock()
    mock_cursor = mocker.MagicMock()
    mock_conn.cursor.return_value = mock_cursor
    mocker.patch("routes.auth.get_db_connection", return_value=mock_conn)

    # Simulate the login query returning a user row
    import hashlib
    test_password = "testpass123"
    test_hash = hashlib.sha256(test_password.encode()).hexdigest()
    mock_cursor.fetchone.return_value = (1, "testuser", test_hash)

    response = client.post(
        "/api/auth/login",
        json={"username": "testuser", "password": test_password},
    )

    token = response.get_json().get("access_token", "")
    return {"Authorization": f"Bearer {token}"}
