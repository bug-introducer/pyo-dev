"""
LEARN: Django TestCase
========================
Django's TestCase automatically wraps each test method in a database
transaction that is rolled back after the test. This means:
  - Tests can freely create database rows
  - Those rows never persist between tests
  - Tests are isolated from each other

APIClient (from DRF) is similar to Flask's test_client() — it lets you
make HTTP requests to your Django app without a real server.

reverse('view-name') looks up the URL for a named view, so your tests
are not hardcoded to URL strings.
"""

from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth.hashers import make_password

from .models import User


class UserRegistrationTest(TestCase):

    def setUp(self):
        """setUp runs before each test method."""
        self.client = APIClient()
        self.register_url = reverse("register")

    def test_register_success(self):
        """Valid registration data creates a user and returns 201."""
        # TODO 1: POST valid data to the register endpoint and assert:
        #   - status_code == 201
        #   - response contains 'username' field
        #   - a User row exists in the database
        #
        # HINT:
        #   response = self.client.post(self.register_url, {
        #       "username": "alice",
        #       "email": "alice@example.com",
        #       "password": "securepass123",
        #   }, format="json")
        #   self.assertEqual(response.status_code, 201)
        #   self.assertIn("username", response.data)
        #   self.assertTrue(User.objects.filter(username="alice").exists())
        pass

    def test_register_duplicate_username(self):
        """Registering with an existing username returns 400."""
        # TODO 2: Create a user, then try to register with the same username.
        # Assert the second request returns 400.
        # HINT:
        #   User.objects.create(username="alice", email="a@example.com",
        #                        password_hash=make_password("pass"))
        #   response = self.client.post(self.register_url, {
        #       "username": "alice", "email": "other@example.com", "password": "pass12345"
        #   }, format="json")
        #   self.assertEqual(response.status_code, 400)
        pass

    def test_register_invalid_email(self):
        """Invalid email format returns 400."""
        # TODO 3: POST with email="not-an-email", assert 400.
        pass

    def test_register_password_too_short(self):
        """Password shorter than 8 characters returns 400."""
        # TODO 4: POST with password="abc", assert 400.
        pass

    def test_register_username_with_spaces(self):
        """Username containing a space returns 400."""
        # TODO 5: POST with username="alice smith", assert 400.
        # This tests the custom validate_username() method in the serializer.
        pass


class UserLoginTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.login_url = reverse("login")
        # Create a test user to log in with
        self.test_password = "testpass123"
        self.user = User.objects.create(
            username="testuser",
            email="test@example.com",
            password_hash=make_password(self.test_password),
        )

    def test_login_success(self):
        """Correct credentials return 200 with access and refresh tokens."""
        # TODO 6: POST login credentials and assert:
        #   - status_code == 200
        #   - response contains 'access' key
        #   - response contains 'refresh' key
        # HINT:
        #   response = self.client.post(self.login_url, {
        #       "username": "testuser",
        #       "password": self.test_password,
        #   }, format="json")
        #   self.assertEqual(response.status_code, 200)
        #   self.assertIn("access", response.data)
        pass

    def test_login_wrong_password(self):
        """Wrong password returns 401."""
        # TODO 7: POST with correct username but wrong password, assert 401.
        pass

    def test_login_unknown_user(self):
        """Username that does not exist returns 404."""
        # TODO 8: POST with a username that was never registered, assert 404.
        pass

    def test_login_missing_fields(self):
        """Missing username or password returns 400."""
        # TODO 9: POST with only username (no password), assert 400.
        pass
