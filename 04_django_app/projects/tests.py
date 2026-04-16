"""
Tests for project endpoints.

LEARN: Force authentication in tests
======================================
When testing endpoints that require authentication, you can use
force_authenticate() instead of going through the full login flow:

  self.client.force_authenticate(user=self.user)
  response = self.client.get('/api/projects/')

This is faster and avoids depending on the login endpoint working correctly.
"""

from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth.hashers import make_password

from users.models import User
from .models import Project


class ProjectListTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create(
            username="alice",
            email="alice@example.com",
            password_hash=make_password("pass12345"),
        )
        self.client.force_authenticate(user=self.user)

    def test_list_projects_authenticated(self):
        """Authenticated user can list projects."""
        # TODO 1: Create 2 projects, GET /api/projects/, assert 200 and count == 2.
        # HINT:
        #   Project.objects.create(name="P1", key="P1", owner=self.user)
        #   Project.objects.create(name="P2", key="P2", owner=self.user)
        #   response = self.client.get(reverse("project-list"))
        #   self.assertEqual(response.status_code, 200)
        #   self.assertEqual(len(response.data), 2)
        pass

    def test_list_projects_unauthenticated(self):
        """Unauthenticated request returns 401."""
        # TODO 2: Create an unauthenticated client, GET /api/projects/, assert 401.
        # HINT:
        #   unauth_client = APIClient()  # no force_authenticate
        #   response = unauth_client.get(reverse("project-list"))
        #   self.assertEqual(response.status_code, 401)
        pass


class ProjectCreateTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create(
            username="bob",
            email="bob@example.com",
            password_hash=make_password("pass12345"),
        )
        self.client.force_authenticate(user=self.user)

    def test_create_project_success(self):
        """Valid data creates a project and returns 201."""
        # TODO 3: POST project data, assert 201.
        # Assert the project now exists in the database.
        # Assert the owner is the authenticated user.
        # HINT:
        #   response = self.client.post(reverse("project-list"), {
        #       "name": "New Project", "key": "NEW", "description": "Test"
        #   }, format="json")
        #   self.assertEqual(response.status_code, 201)
        #   self.assertTrue(Project.objects.filter(key="NEW").exists())
        pass

    def test_create_project_duplicate_key(self):
        """Creating a project with a duplicate key returns 400."""
        # TODO 4: Create a project with key="DUPE", then try again, assert 400.
        pass

    def test_create_project_invalid_key(self):
        """Lowercase key returns 400."""
        # TODO 5: POST with key="lowercase", assert 400.
        # This tests the validate_key() method in ProjectCreateSerializer.
        pass


class ProjectDetailTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create(
            username="carol",
            email="carol@example.com",
            password_hash=make_password("pass12345"),
        )
        self.client.force_authenticate(user=self.user)
        self.project = Project.objects.create(
            name="Test Project", key="TEST", owner=self.user
        )

    def test_retrieve_project(self):
        """Can retrieve a project by id."""
        # TODO 6: GET /api/projects/<id>/, assert 200, check 'key' field.
        # HINT: reverse("project-detail", kwargs={"pk": self.project.pk})
        pass

    def test_delete_project(self):
        """Can delete an owned project."""
        # TODO 7: DELETE /api/projects/<id>/, assert 204, check DB is empty.
        pass
