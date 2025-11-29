from django.db import models
from apps.consultations.models import Consultation

class Payment(models.Model):
    consultation = models.OneToOneField(Consultation, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=32, choices=[('pending','pending'),('succeeded','succeeded'),('failed','failed')])
    provider = models.CharField(max_length=64)
    provider_payment_id = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
