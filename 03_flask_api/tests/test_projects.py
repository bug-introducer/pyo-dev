"""
Tests for project endpoints.

LEARN: Testing authenticated endpoints
========================================
Routes decorated with @jwt_required() need an Authorization header.
Use the auth_headers fixture from conftest.py to get pre-built headers.

  def test_something(self, client, auth_headers, mocker):
      response = client.get("/api/projects/", headers=auth_headers)
"""

import pytest


class TestListProjects:
    """Tests for GET /api/projects/"""

    def test_list_projects_returns_200(self, client, auth_headers, mocker):
        """Authenticated request returns 200 with a list of projects."""
        # TODO 1: Mock get_db_connection to return a list of project rows,
        #         GET /api/projects/, and assert:
        #           - status_code == 200
        #           - response is a list (JSON array)
        #
        # HINT:
        #   mock_conn = mocker.MagicMock()
        #   mock_cursor = mocker.MagicMock()
        #   mock_conn.cursor.return_value = mock_cursor
        #   mocker.patch("routes.projects.get_db_connection", return_value=mock_conn)
        #
        #   # Simulate two project rows: (id, name, key, description, owner_id, created_at)
        #   mock_cursor.fetchall.return_value = [
        #       (1, "Backend API", "API", "Core API", 1, None),
        #       (2, "Mobile App", "APP", "Mobile front-end", 2, None),
        #   ]
        #
        #   response = client.get("/api/projects/", headers=auth_headers)
        #   assert response.status_code == 200
        #   data = response.get_json()
        #   assert isinstance(data, list)
        #   assert len(data) == 2
        pass

    def test_list_projects_requires_auth(self, client):
        """Request without Authorization header returns 401."""
        # TODO 2: GET /api/projects/ without auth headers.
        #         Assert status_code == 401.
        # HINT: client.get("/api/projects/")  — no headers arg
        pass


class TestCreateProject:
    """Tests for POST /api/projects/"""

    def test_create_project_success(self, client, auth_headers, mocker):
        """Valid project data returns 201."""
        # TODO 3: Mock DB, POST a project, assert 201.
        # HINT:
        #   mocker.patch("routes.projects.get_db_connection", return_value=mock_conn)
        #   mock_cursor.execute.return_value = None
        #   mock_cursor.fetchval.return_value = 1   # new project id
        #   response = client.post("/api/projects/", headers=auth_headers, json={
        #       "name": "Test Project", "key": "TEST"
        #   })
        #   assert response.status_code == 201
        pass

    def test_create_project_missing_name(self, client, auth_headers):
        """Request missing 'name' returns 400."""
        # TODO 4: POST without 'name' field, assert 400.
        pass

    def test_create_project_missing_key(self, client, auth_headers):
        """Request missing 'key' returns 400."""
        # TODO 5: POST without 'key' field, assert 400.
        pass


class TestGetProject:
    """Tests for GET /api/projects/<id>"""

    def test_get_project_success(self, client, auth_headers, mocker):
        """Existing project id returns 200 with project data."""
        # TODO 6: Mock DB to return a project row, GET /api/projects/1,
        #         assert 200 and response contains 'id', 'name', 'key'.
        pass

    def test_get_project_not_found(self, client, auth_headers, mocker):
        """Non-existent project id returns 404."""
        # TODO 7: Mock DB cursor.fetchone() to return None, assert 404.
        pass


class TestProjectTasks:
    """Tests for GET /api/projects/<id>/tasks"""

    def test_list_project_tasks(self, client, auth_headers, mocker):
        """Returns list of tasks for a project."""
        # TODO 8: Mock DB to return task rows, GET /api/projects/1/tasks,
        #         assert 200 and response is a list.
        pass
