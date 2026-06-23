"""WSGI config for campus_recruitment project."""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_recruitment.settings')
application = get_wsgi_application()
