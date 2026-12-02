from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Appointment
from .serializers import AppointmentSerializer, AppointmentCreateSerializer


class IsOwnerOrDoctor(permissions.BasePermission):
    """
    Permission personnalisée : le patient peut voir ses propres RDV,
    le médecin peut voir ses RDV, les admins voient tout.
    """
    
    def has_object_permission(self, request, view, obj):
        # Les admins ont tous les droits
        if request.user.is_staff:
            return True
        
        # Le patient peut voir/modifier ses propres rendez-vous
        try:
            if request.user.patient == obj.patient:
                return True
        except:
            pass
        
        # Le médecin peut voir/modifier ses rendez-vous
        try:
            if request.user.doctor == obj.doctor:
                return True
        except:
            pass
        
        return False


class AppointmentViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les rendez-vous
    """
    queryset = Appointment.objects.all().select_related('doctor', 'patient')
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrDoctor]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return AppointmentCreateSerializer
        return AppointmentSerializer
    
    def get_queryset(self):
        """Filtrer les rendez-vous selon l'utilisateur"""
        user = self.request.user
        queryset = Appointment.objects.all().select_related('doctor', 'patient')
        
        # Les admins voient tout
        if user.is_staff:
            return queryset
        
        # Les médecins voient leurs rendez-vous
        try:
            if hasattr(user, 'doctor'):
                return queryset.filter(doctor=user.doctor)
        except:
            pass
        
        # Les patients voient leurs rendez-vous
        try:
            if hasattr(user, 'patient'):
                return queryset.filter(patient=user.patient)
        except:
            pass
        
        return queryset.none()
    
    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        """Rendez-vous à venir"""
        queryset = self.get_queryset().filter(
            appointment_date__gte=timezone.now(),
            status__in=['PENDING', 'CONFIRMED']
        ).order_by('appointment_date')
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def past(self, request):
        """Rendez-vous passés"""
        queryset = self.get_queryset().filter(
            appointment_date__lt=timezone.now()
        ).order_by('-appointment_date')
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        """Confirmer un rendez-vous (médecin seulement)"""
        appointment = self.get_object()
        
        # Vérifier que l'utilisateur est le médecin du rendez-vous
        try:
            if request.user.doctor != appointment.doctor:
                return Response(
                    {'error': 'Seul le médecin concerné peut confirmer ce rendez-vous.'},
                    status=status.HTTP_403_FORBIDDEN
                )
        except:
            return Response(
                {'error': 'Vous devez être médecin pour confirmer un rendez-vous.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        if appointment.status == 'PENDING':
            appointment.status = 'CONFIRMED'
            appointment.save()
            serializer = self.get_serializer(appointment)
            return Response(serializer.data)
        else:
            return Response(
                {'error': 'Ce rendez-vous ne peut pas être confirmé.'},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Annuler un rendez-vous"""
        appointment = self.get_object()
        
        if appointment.status in ['PENDING', 'CONFIRMED']:
            appointment.status = 'CANCELLED'
            appointment.save()
            serializer = self.get_serializer(appointment)
            return Response(serializer.data)
        else:
            return Response(
                {'error': 'Ce rendez-vous ne peut pas être annulé.'},
                status=status.HTTP_400_BAD_REQUEST
            )
