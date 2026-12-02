from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Doctor, Patient, Specialty
from .serializers import DoctorSerializer, PatientSerializer, SpecialtySerializer


class SpecialtyViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet pour les spécialités (lecture seule)
    """
    queryset = Specialty.objects.all()
    serializer_class = SpecialtySerializer
    permission_classes = [permissions.AllowAny]


class DoctorViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet pour les médecins (lecture seule pour les non-médecins)
    """
    queryset = Doctor.objects.all().prefetch_related('specialties')
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    @action(detail=True, methods=['get'])
    def appointments(self, request, pk=None):
        """Récupérer les rendez-vous d'un médecin"""
        doctor = self.get_object()
        from AppointmentApp.serializers import AppointmentSerializer
        appointments = doctor.appointments.all().order_by('-appointment_date')
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)


class PatientViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les patients
    """
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filtrer les patients visibles selon les permissions"""
        user = self.request.user
        if user.is_staff:
            return Patient.objects.all()
        # Les patients ne peuvent voir que leur propre profil
        try:
            return Patient.objects.filter(pk=user.patient.pk)
        except:
            return Patient.objects.none()
    
    @action(detail=True, methods=['get'])
    def appointments(self, request, pk=None):
        """Récupérer les rendez-vous d'un patient"""
        patient = self.get_object()
        from AppointmentApp.serializers import AppointmentSerializer
        appointments = patient.appointments.all().order_by('-appointment_date')
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)
