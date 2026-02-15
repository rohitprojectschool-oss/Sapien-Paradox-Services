# create_superuser.py

import os
import django

# Load settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

# Superuser credentials
USERNAME = "admin"
EMAIL = "admin@example.com"
PASSWORD = "admin"  # change to your own

# Check if superuser exists
if not User.objects.filter(username=USERNAME).exists():
    User.objects.create_superuser(USERNAME, EMAIL, PASSWORD)
    print("Superuser created successfully!")
else:
    print("Superuser already exists.")