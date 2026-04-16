"""
WSGI config for taskmanager project.

WSGI (Web Server Gateway Interface) is the standard interface between
Python web applications and web servers (like gunicorn or uwsgi).

When you run `python manage.py runserver`, Django uses this file to
set up the application. In production, your server (gunicorn, etc.)
will point at this file directly.

See: https://docs.djangoproject.com/en/5.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "taskmanager.settings")

application = get_wsgi_application()
