from django.urls import path, include
from rest_framework.routers import DefaultRouter
from AccountApp.api_views import DoctorViewSet, PatientViewSet, SpecialtyViewSet
from AppointmentApp.api_views import AppointmentViewSet

# Créer le router
router = DefaultRouter()
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'patients', PatientViewSet, basename='patient')
router.register(r'specialties', SpecialtyViewSet, basename='specialty')
router.register(r'appointments', AppointmentViewSet, basename='appointment')

urlpatterns = [
    path('', include(router.urls)),
    path('auth/', include('rest_framework.urls')),  # Pour l'authentification DRF
]
