from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [('patient','patient'),('doctor','doctor'),('admin','admin')]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='patient')
    phone = models.CharField(max_length=15, blank=True, null=True)
    mfa_enabled = models.BooleanField(default=False)

class Profile(models.Model):
    user = models.OneToOneField('users.User', on_delete=models.CASCADE, related_name='profile')
    dob = models.DateField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
