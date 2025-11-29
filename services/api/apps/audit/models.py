from django.db import models
from apps.users.models import User

class AuditLog(models.Model):
    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=256)
    object_type = models.CharField(max_length=64)
    object_id = models.CharField(max_length=128, null=True)
    metadata = models.JSONField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
