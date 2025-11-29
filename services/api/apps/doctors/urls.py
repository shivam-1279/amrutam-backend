from django.urls import path
from .views import DoctorListView, SlotListView

urlpatterns = [
    path('', DoctorListView.as_view(), name='doctors-list'),
    path('slots/', SlotListView.as_view(), name='slots-list'),
]
