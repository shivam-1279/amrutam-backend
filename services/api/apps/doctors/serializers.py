from rest_framework import serializers
from .models import Doctor, AvailabilitySlot

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['id','user','specialization','qualifications','rating']

class AvailabilitySlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = AvailabilitySlot
        fields = ['id','doctor','start_at','end_at','capacity','is_active']
