from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('staff', 'Warehouse Staff'),
    ]
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='staff')
    phone = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
        indexes = [
            models.Index(fields=['role']),
            models.Index(fields=['username']),
        ]
    
    def __str__(self):
        return f"{self.username} ({self.role})"
    
    @property
    def is_admin(self):
        """
        Check if user is admin.
        Returns False for anonymous users or non-admin users.
        """
        if not hasattr(self, 'role'):
            return False
        return self.role == 'admin'
    
    @property
    def is_staff_user(self):
        """
        Check if user is staff.
        Returns False for anonymous users or non-staff users.
        """
        if not hasattr(self, 'role'):
            return False
        return self.role == 'staff'