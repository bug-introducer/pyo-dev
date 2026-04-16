"""
LEARN: Django URL Configuration
==================================
Django routes incoming requests by matching the URL against patterns
defined here and in each app's urls.py.

include() lets you delegate a URL prefix to another urls.py file.
This keeps the root urls.py short and delegates the details to each app.

DRF Routers auto-generate URL patterns for ViewSets:
  router.register('tasks', TaskViewSet)
  # Generates:
  #   GET  /tasks/         → list
  #   POST /tasks/         → create
  #   GET  /tasks/<id>/    → retrieve
  #   PUT  /tasks/<id>/    → update
  #   DELETE /tasks/<id>/  → destroy
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin panel — visit /admin/ in the browser
    path("admin/", admin.site.urls),

    # User authentication routes (register, login)
    path("api/users/", include("users.urls")),

    # TODO 1: Include the projects app URLs
    # HINT: path("api/projects/", include("projects.urls")),

    # YOUR CODE HERE


    # TODO 2: Include the tasks app URLs
    # HINT: path("api/tasks/", include("tasks.urls")),

    # YOUR CODE HERE
]
