"""
URL patterns for the users app.

These are included in the root urls.py under '/api/users/',
so the full paths are:
  POST /api/users/register/
  POST /api/users/login/
"""

from django.urls import path

from .views import RegisterView, LoginView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
]
