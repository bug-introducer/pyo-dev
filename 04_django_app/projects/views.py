"""
LEARN: DRF ModelViewSet
========================
ModelViewSet automatically provides these actions for a queryset:
  list()     → GET  /projects/
  create()   → POST /projects/
  retrieve() → GET  /projects/<id>/
  update()   → PUT  /projects/<id>/
  partial_update() → PATCH /projects/<id>/
  destroy()  → DELETE /projects/<id>/

You override specific methods to customise the behaviour.

perform_create(serializer) is called by create() after validation.
It lets you set fields that should not come from the user (like owner).
"""

from rest_framework import viewsets, permissions
from rest_framework.response import Response

from .models import Project
from .serializers import ProjectSerializer, ProjectCreateSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    """Full CRUD for Projects."""

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """Return the queryset of projects to operate on.

        TODO 1: Return all projects for now.
        HINT: return Project.objects.all()

        BONUS: Filter to show only projects where the requesting user
        is the owner OR has at least one task assigned to them.
        """
        # YOUR CODE HERE
        pass

    def get_serializer_class(self):
        """Return different serializers for reading vs creating.

        TODO 2: Return ProjectCreateSerializer when the action is 'create',
                and ProjectSerializer for all other actions (list, retrieve, etc.).
        HINT:
            if self.action == 'create':
                return ProjectCreateSerializer
            return ProjectSerializer
        """
        # YOUR CODE HERE
        pass

    def perform_create(self, serializer):
        """Save the project with the current authenticated user as the owner.

        TODO 3: Call serializer.save() with owner set to the current request user.
        LEARN: request.user gives you the authenticated User model instance in DRF.
               Since we have a custom User model (not Django's auth User), this
               works because we are using JWT authentication that sets request.user.
        HINT:
            serializer.save(owner=self.request.user)

        Note: This only works correctly once JWT authentication is wired up.
        In tests, you may need to force-authenticate.
        """
        # YOUR CODE HERE
        pass
