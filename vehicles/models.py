from django.db import models
from django.contrib.auth.models import User, Group
from django.core.exceptions import PermissionDenied
from django.core.validators import RegexValidator
# Create your models here.


class Vehicle(models.Model):
    VEHICLE_TYPES = (
        ('two', 'Two Wheeler'),
        ('three', 'Three Wheeler'),
        ('four', 'Four Wheeler'),
    )

    vehicle_number = models.CharField(max_length=20, unique=True, validators=[
            RegexValidator(
                regex=r'^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]+$',
                message="Vehicle number must contain both letters and digits (no special characters)."
            )
        ])
    vehicle_type = models.CharField(max_length=10, choices=VEHICLE_TYPES)
    vehicle_model = models.CharField(max_length=100)
    vehicle_description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.vehicle_number} - {self.vehicle_model}"


class UserAccessManager:
    def __init__(self, user):
        self.user = user

    def can_view(self):
        return self.user.is_authenticated

    def can_edit(self):
        return self.user.is_authenticated and (self.user.groups.filter(name='Admin').exists() or self.user.is_superuser)
    
    def can_create(self):
        return self.user.is_superuser

    def can_delete(self):
        return self.user.is_superuser 
