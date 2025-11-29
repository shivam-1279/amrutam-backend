from django.db import models
from apps.users.models import User
from apps.doctors.models import Doctor, AvailabilitySlot

class Consultation(models.Model):
    STATUS_CHOICES = [('scheduled','scheduled'),('in_progress','in_progress'),('completed','completed'),('cancelled','cancelled')]
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='consultations')
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, related_name='consultations')
    slot = models.ForeignKey(AvailabilitySlot, on_delete=models.SET_NULL, null=True)
    scheduled_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    idempotency_key = models.CharField(max_length=128, null=True, blank=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
