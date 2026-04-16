"""
LEARN: ViewSets with custom @action endpoints
===============================================
ModelViewSet gives you full CRUD for free.

The @action decorator adds extra custom endpoints beyond basic CRUD.
They are accessible at: /<resource>/<pk>/<action_url>/

  @action(detail=True, methods=['post'])
  def comments(self, request, pk=None):
      # This generates: POST /tasks/<id>/comments/

  @action(detail=True, methods=['patch'])
  def transition(self, request, pk=None):
      # This generates: PATCH /tasks/<id>/transition/

detail=True means the action applies to a specific object (has <pk> in URL).
detail=False would apply to the whole collection (no <pk>).
"""

from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Task, Comment
from .serializers import (
    TaskSerializer,
    TaskCreateSerializer,
    TaskUpdateSerializer,
    CommentSerializer,
)


class TaskViewSet(viewsets.ModelViewSet):
    """Full CRUD for Tasks, plus custom comment and transition actions."""

    permission_classes = [permissions.IsAuthenticated]
    queryset = Task.objects.select_related("project", "assignee", "reporter").all()

    def get_serializer_class(self):
        """Return different serializers depending on the action.

        TODO 1: Return:
          - TaskCreateSerializer for 'create' action
          - TaskUpdateSerializer for 'update' and 'partial_update' actions
          - TaskSerializer for everything else (list, retrieve)
        HINT:
            if self.action == 'create':
                return TaskCreateSerializer
            if self.action in ('update', 'partial_update'):
                return TaskUpdateSerializer
            return TaskSerializer
        """
        # YOUR CODE HERE
        pass

    def perform_create(self, serializer):
        """Set the reporter to the current authenticated user.

        TODO 2: Call serializer.save() with reporter=self.request.user
        HINT: serializer.save(reporter=self.request.user)
        """
        # YOUR CODE HERE
        pass

    @action(detail=True, methods=["post"])
    def comments(self, request, pk=None):
        """Add a comment to a task.

        URL: POST /api/tasks/<id>/comments/
        Expected body: { "content": "This looks good!" }

        TODO 3: Get the task object using self.get_object() (handles 404 automatically).
                Create a comment linked to this task and the current user.
        HINT:
            task = self.get_object()
            serializer = CommentSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(task=task, author=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        """
        # YOUR CODE HERE
        pass

    @action(detail=True, methods=["patch"])
    def transition(self, request, pk=None):
        """Change a task's status.

        URL: PATCH /api/tasks/<id>/transition/
        Expected body: { "status": "IN_PROGRESS" }

        TODO 4: Validate the new status value, then update the task.
        Valid transitions: TODO → IN_PROGRESS → IN_REVIEW → DONE
        (For now, just validate the status is valid — don't enforce ordering.)
        HINT:
            task = self.get_object()
            new_status = request.data.get('status')
            valid_statuses = [s[0] for s in Task.STATUS_CHOICES]
            if new_status not in valid_statuses:
                return Response(
                    {"error": f"Invalid status. Must be one of {valid_statuses}"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            task.status = new_status
            task.save(update_fields=['status', 'updated_at'])
            return Response(TaskSerializer(task).data)
        """
        # YOUR CODE HERE
        pass
