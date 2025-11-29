from django.urls import path
from .views import RegisterView, MeView
from rest_framework.authtoken import views as drf_views

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('me/', MeView.as_view(), name='me'),
    path('token/', drf_views.obtain_auth_token, name='api-token'),
]
