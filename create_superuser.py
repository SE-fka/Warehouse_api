import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'warehouse_api.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.db import IntegrityError

User = get_user_model()

try:
    # Create admin user
    admin_user = User.objects.create_superuser(
        username='admin',
        email='admin@warehouse.com',
        password='admin123',
        first_name='Admin',
        last_name='User',
        role='admin'
    )
    print(f"Superuser created successfully: admin/admin123")
    
    # Create staff user
    staff_user = User.objects.create_user(
        username='staff',
        email='staff@warehouse.com',
        password='staff123',
        first_name='Staff',
        last_name='User',
        role='staff'
    )
    print(f"Staff user created successfully: staff/staff123")
    
    print("Users created successfully!")
    
except IntegrityError as e:
    print(f"Error creating user: {e}")
    print("Users might already exist.")
except Exception as e:
    print(f"Unexpected error: {e}")