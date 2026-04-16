"""
Tests for task endpoints.

By this point you understand the pattern:
  1. Mock get_db_connection
  2. Set up mock cursor return values
  3. Make the request with auth headers
  4. Assert the response
"""

import pytest


class TestCreateTask:
    """Tests for POST /api/tasks/"""

    def test_create_task_success(self, client, auth_headers, mocker):
        """Valid task data returns 201."""
        # TODO 1: Mock DB, POST a task with title and project_id, assert 201.
        # HINT:
        #   response = client.post("/api/tasks/", headers=auth_headers, json={
        #       "title": "Fix login bug",
        #       "project_id": 1,
        #       "priority": "HIGH"
        #   })
        #   assert response.status_code == 201
        pass

    def test_create_task_missing_title(self, client, auth_headers):
        """Request without 'title' returns 400."""
        # TODO 2: POST without title, assert 400.
        pass

    def test_create_task_invalid_priority(self, client, auth_headers, mocker):
        """Invalid priority value returns 400."""
        # TODO 3: POST with priority="SUPER_HIGH", assert 400.
        pass

    def test_create_task_requires_auth(self, client):
        """Request without auth returns 401."""
        # TODO 4: POST without headers, assert 401.
        pass


class TestGetTask:
    """Tests for GET /api/tasks/<id>"""

    def test_get_task_success(self, client, auth_headers, mocker):
        """Existing task id returns 200 with task data."""
        # TODO 5: Mock DB fetchone to return a task row (10 fields), assert 200.
        # HINT: The Task.from_row() expects 10 values:
        #   (id, title, description, status, priority, project_id,
        #    assignee_id, reporter_id, created_at, updated_at)
        pass

    def test_get_task_not_found(self, client, auth_headers, mocker):
        """Non-existent task id returns 404."""
        # TODO 6: Mock fetchone to return None, GET /api/tasks/999, assert 404.
        pass


class TestUpdateTask:
    """Tests for PUT /api/tasks/<id>"""

    def test_update_task_status(self, client, auth_headers, mocker):
        """Valid status update returns 200."""
        # TODO 7: Mock DB (fetchone returns existing task, execute for update),
        #         PUT with {"status": "IN_PROGRESS"}, assert 200.
        pass

    def test_update_task_invalid_status(self, client, auth_headers, mocker):
        """Invalid status value returns 400."""
        # TODO 8: PUT with {"status": "BANANA"}, assert 400.
        pass


class TestDeleteTask:
    """Tests for DELETE /api/tasks/<id>"""

    def test_delete_task_success(self, client, auth_headers, mocker):
        """Deleting an existing task returns 200."""
        # TODO 9: Mock DB fetchone to return a task row, DELETE /api/tasks/1, assert 200.
        pass

    def test_delete_task_not_found(self, client, auth_headers, mocker):
        """Deleting a non-existent task returns 404."""
        # TODO 10: Mock fetchone to return None, DELETE /api/tasks/999, assert 404.
        pass


class TestAddComment:
    """Tests for POST /api/tasks/<id>/comments"""

    def test_add_comment_success(self, client, auth_headers, mocker):
        """Valid comment data returns 201."""
        # TODO 11: Mock DB (task exists, insert comment), POST comment, assert 201.
        # HINT: response = client.post("/api/tasks/1/comments", headers=auth_headers,
        #                              json={"content": "Looks good!"})
        pass

    def test_add_comment_missing_content(self, client, auth_headers, mocker):
        """Comment without 'content' returns 400."""
        # TODO 12: POST without content field, assert 400.
        pass
