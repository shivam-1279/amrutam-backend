from rest_framework import generics, status, permissions
from rest_framework.response import Response
from django.db import transaction
from django_redis import get_redis_connection
from .models import Consultation
from .serializers import ConsultationCreateSerializer

redis = None
try:
    redis = get_redis_connection('default')
except Exception:
    redis = None

class ConsultationCreateView(generics.CreateAPIView):
    queryset = Consultation.objects.all()
    serializer_class = ConsultationCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        idemp_key = request.headers.get('Idempotency-Key')
        if not idemp_key:
            return Response({'detail':'Idempotency-Key header required'}, status=status.HTTP_400_BAD_REQUEST)
        existing = Consultation.objects.filter(idempotency_key=idemp_key).first()
        if existing:
            return Response({'id': existing.id, 'status': existing.status}, status=status.HTTP_200_OK)
        slot_id = request.data.get('slot')
        lock_acquired = True
        lock = None
        if redis:
            lock_key = f"lock:slot:{slot_id}"
            lock = redis.lock(lock_key, timeout=10)
            lock_acquired = lock.acquire(blocking=True, blocking_timeout=3)
        if not lock_acquired:
            return Response({'detail':'Slot busy, retry'}, status=status.HTTP_429_TOO_MANY_REQUESTS)
        try:
            with transaction.atomic():
                serializer = self.get_serializer(data=request.data)
                serializer.is_valid(raise_exception=True)
                consultation = serializer.save(patient=request.user, idempotency_key=idemp_key)
            return Response({'id': consultation.id, 'status': consultation.status}, status=status.HTTP_201_CREATED)
        finally:
            if lock:
                try:
                    lock.release()
                except Exception:
                    pass
