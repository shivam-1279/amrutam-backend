import pytest
from django.contrib.auth import get_user_model
from apps.doctors.models import Doctor, AvailabilitySlot
from django.utils import timezone
from datetime import timedelta

User = get_user_model()

@pytest.mark.django_db
def test_book_consultation(client):
    user = User.objects.create_user(username='patient1', password='pass123', role='patient')
    doctor_user = User.objects.create_user(username='doc1', password='pass123', role='doctor')
    doctor = Doctor.objects.create(user=doctor_user, specialization='cardiology')
    slot = AvailabilitySlot.objects.create(doctor=doctor, start_at=timezone.now()+timedelta(days=1), end_at=timezone.now()+timedelta(days=1,hours=1), capacity=1)
    # login
    client.login(username='patient1', password='pass123')
    resp = client.post('/api/consultations/', data={'doctor': doctor.id, 'slot': slot.id, 'scheduled_at': slot.start_at.isoformat()}, HTTP_IDEMPOTENCY_KEY='abc-123')
    assert resp.status_code in (200,201)
