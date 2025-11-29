from django.db import models
from apps.users.models import User

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor')
    specialization = models.CharField(max_length=120)
    qualifications = models.TextField(blank=True)
    rating = models.FloatField(default=0.0)

class AvailabilitySlot(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='slots')
    start_at = models.DateTimeField()
    end_at = models.DateTimeField()
    capacity = models.IntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        indexes = [models.Index(fields=['doctor','start_at'])]
