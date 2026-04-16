"""
Task URL configuration using DRF Router.

The router registers TaskViewSet and automatically generates:
  GET    /api/tasks/                      → list
  POST   /api/tasks/                      → create
  GET    /api/tasks/<pk>/                 → retrieve
  PUT    /api/tasks/<pk>/                 → update
  PATCH  /api/tasks/<pk>/                 → partial_update
  DELETE /api/tasks/<pk>/                 → destroy
  POST   /api/tasks/<pk>/comments/        → TaskViewSet.comments action
  PATCH  /api/tasks/<pk>/transition/      → TaskViewSet.transition action
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import TaskViewSet

router = DefaultRouter()
router.register("", TaskViewSet, basename="task")

urlpatterns = [
    path("", include(router.urls)),
]
