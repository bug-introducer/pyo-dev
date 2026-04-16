"""
LEARN: DRF Routers
===================
A Router automatically creates URL patterns for a ViewSet.
You register the ViewSet once, and the router generates all the URLs.

DefaultRouter also creates a root API browser page at the registered prefix.

Result of registering ProjectViewSet:
  GET    /api/projects/        → list
  POST   /api/projects/        → create
  GET    /api/projects/<pk>/   → retrieve
  PUT    /api/projects/<pk>/   → update
  PATCH  /api/projects/<pk>/   → partial_update
  DELETE /api/projects/<pk>/   → destroy
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import ProjectViewSet

router = DefaultRouter()
router.register("", ProjectViewSet, basename="project")

urlpatterns = [
    path("", include(router.urls)),
]
