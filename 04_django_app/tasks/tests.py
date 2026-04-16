"""
Tests for task endpoints.

At this point you understand the full pattern:
  setUp → create test data → authenticate → make request → assert response

The tests here build on what you learned in users/tests.py and projects/tests.py.
"""

from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth.hashers import make_password

from users.models import User
from projects.models import Project
from .models import Task, Comment


class TaskSetUpMixin:
    """Shared setUp logic for task tests."""

    def setUp(self):
        self.client = APIClient()

        self.alice = User.objects.create(
            username="alice", email="alice@example.com",
            password_hash=make_password("pass12345"),
        )
        self.bob = User.objects.create(
            username="bob", email="bob@example.com",
            password_hash=make_password("pass12345"),
        )
        self.project = Project.objects.create(
            name="Backend API", key="API", owner=self.alice
        )

        self.client.force_authenticate(user=self.alice)


class TaskCreateTest(TaskSetUpMixin, TestCase):

    def test_create_task_success(self):
        """Valid task data returns 201 with task id."""
        # TODO 1: POST a task with title and project id, assert 201.
        # HINT:
        #   response = self.client.post(reverse("task-list"), {
        #       "title": "Fix login bug",
        #       "project": self.project.pk,
        #       "priority": "HIGH",
        #   }, format="json")
        #   self.assertEqual(response.status_code, 201)
        pass

    def test_create_task_sets_reporter(self):
        """The reporter should be set to the authenticated user automatically."""
        # TODO 2: Create a task, then fetch it and assert reporter is alice.
        # HINT: After creating, GET the task and check response.data['reporter']['username'] == 'alice'
        pass

    def test_create_task_missing_title(self):
        """Task without title returns 400."""
        # TODO 3: POST without 'title', assert 400.
        pass

    def test_create_task_invalid_priority(self):
        """Invalid priority returns 400."""
        # TODO 4: POST with priority="SUPER_HIGH", assert 400.
        pass


class TaskUpdateTest(TaskSetUpMixin, TestCase):

    def setUp(self):
        super().setUp()
        self.task = Task.objects.create(
            title="Initial title",
            project=self.project,
            reporter=self.alice,
            priority="MEDIUM",
        )

    def test_update_task_status(self):
        """PATCH updates the task status."""
        # TODO 5: PATCH /api/tasks/<id>/ with {"status": "IN_PROGRESS"}, assert 200.
        # Assert task.status was updated in the DB.
        # HINT:
        #   url = reverse("task-detail", kwargs={"pk": self.task.pk})
        #   response = self.client.patch(url, {"status": "IN_PROGRESS"}, format="json")
        #   self.assertEqual(response.status_code, 200)
        #   self.task.refresh_from_db()
        #   self.assertEqual(self.task.status, "IN_PROGRESS")
        pass

    def test_transition_endpoint(self):
        """PATCH /tasks/<id>/transition/ changes task status."""
        # TODO 6: Use the transition custom action endpoint, assert 200.
        # HINT: The URL is /api/tasks/<pk>/transition/
        #   url = reverse("task-transition", kwargs={"pk": self.task.pk})
        #   response = self.client.patch(url, {"status": "IN_REVIEW"}, format="json")
        #   self.assertEqual(response.status_code, 200)
        pass

    def test_transition_invalid_status(self):
        """Invalid status value on transition returns 400."""
        # TODO 7: PATCH transition with {"status": "BANANA"}, assert 400.
        pass


class TaskCommentTest(TaskSetUpMixin, TestCase):

    def setUp(self):
        super().setUp()
        self.task = Task.objects.create(
            title="A task",
            project=self.project,
            reporter=self.alice,
        )

    def test_add_comment_success(self):
        """Adding a comment to a task returns 201."""
        # TODO 8: POST to /api/tasks/<id>/comments/, assert 201.
        # Assert a Comment row was created in the DB.
        # HINT:
        #   url = reverse("task-comments", kwargs={"pk": self.task.pk})
        #   response = self.client.post(url, {"content": "LGTM!"}, format="json")
        #   self.assertEqual(response.status_code, 201)
        #   self.assertEqual(Comment.objects.filter(task=self.task).count(), 1)
        pass

    def test_add_comment_missing_content(self):
        """Comment without content returns 400."""
        # TODO 9: POST to comments endpoint with no content, assert 400.
        pass

    def test_comment_author_is_current_user(self):
        """The comment author is set to the authenticated user."""
        # TODO 10: Add a comment as alice, check comment.author == alice.
        pass


class TaskDeleteTest(TaskSetUpMixin, TestCase):

    def setUp(self):
        super().setUp()
        self.task = Task.objects.create(
            title="To be deleted",
            project=self.project,
            reporter=self.alice,
        )

    def test_delete_task(self):
        """DELETE /tasks/<id>/ removes the task and returns 204."""
        # TODO 11: DELETE the task, assert 204, assert Task.objects is empty.
        # HINT:
        #   url = reverse("task-detail", kwargs={"pk": self.task.pk})
        #   response = self.client.delete(url)
        #   self.assertEqual(response.status_code, 204)
        #   self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())
        pass
