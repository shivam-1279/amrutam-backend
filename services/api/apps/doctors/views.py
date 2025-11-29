from rest_framework import generics, permissions
from .models import Doctor, AvailabilitySlot
from .serializers import DoctorSerializer, AvailabilitySlotSerializer

class DoctorListView(generics.ListAPIView):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.AllowAny]

class SlotListView(generics.ListAPIView):
    queryset = AvailabilitySlot.objects.filter(is_active=True)
    serializer_class = AvailabilitySlotSerializer
    permission_classes = [permissions.AllowAny]
