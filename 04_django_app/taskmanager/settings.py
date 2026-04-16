"""
Django settings for taskmanager project.

LEARN: settings.py is the central configuration file for a Django project.
All major behaviour is controlled here.

For production deployments, sensitive values should come from environment
variables (via python-dotenv or a secrets manager), never from this file.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Build paths inside the project like this: BASE_DIR / 'subdir'
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key secret in production!
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "django-insecure-dev-key-change-in-production")

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv("DEBUG", "True") == "True"

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]


# =============================================================================
# Application definition
# =============================================================================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party
    "rest_framework",
    "rest_framework_simplejwt",

    # Our apps — Django will look for models.py, views.py etc. in these directories
    "users",
    "projects",
    "tasks",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "taskmanager.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "taskmanager.wsgi.application"


# =============================================================================
# Database
# =============================================================================
# Default: SQLite — file-based, requires zero configuration. Perfect for learning.
# The database file (db.sqlite3) is created automatically on first migration.

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# --- SQL Server (uncomment to use instead of SQLite) ---
# To use SQL Server, install the ODBC driver and set these env vars:
#   DB_SERVER, DB_NAME (and optionally DB_USER, DB_PASSWORD)
#
# DATABASES = {
#     "default": {
#         "ENGINE": "mssql",
#         "NAME": os.getenv("DB_NAME", "taskmanager_db"),
#         "HOST": os.getenv("DB_SERVER", "localhost"),
#         "OPTIONS": {
#             "driver": "ODBC Driver 17 for SQL Server",
#             "trusted_connection": "yes",  # Windows auth; remove for SQL auth
#         },
#     }
# }


# =============================================================================
# Django REST Framework
# =============================================================================
REST_FRAMEWORK = {
    # Require JWT authentication by default on all views
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        # Comment out the next line to make all endpoints public by default
        "rest_framework.permissions.IsAuthenticated",
    ),
}


# =============================================================================
# JWT Settings (djangorestframework-simplejwt)
# =============================================================================
from datetime import timedelta

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=1),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "SIGNING_KEY": os.getenv("JWT_SECRET_KEY", SECRET_KEY),
    "AUTH_HEADER_TYPES": ("Bearer",),
}


# =============================================================================
# Internationalisation
# =============================================================================
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True


# =============================================================================
# Static files
# =============================================================================
STATIC_URL = "static/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
