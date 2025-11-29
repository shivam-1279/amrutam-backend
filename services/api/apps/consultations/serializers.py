from rest_framework import serializers
from .models import Consultation

class ConsultationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consultation
        fields = ['doctor','slot','scheduled_at']
