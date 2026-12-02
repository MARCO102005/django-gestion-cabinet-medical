from rest_framework import serializers
from .models import Appointment
from AccountApp.serializers import DoctorSerializer, PatientSerializer


class AppointmentSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Appointment"""
    
    doctor = DoctorSerializer(read_only=True)
    patient = PatientSerializer(read_only=True)
    doctor_id = serializers.PrimaryKeyRelatedField(
        queryset=Appointment.objects.none(),
        source='doctor',
        write_only=True
    )
    patient_id = serializers.PrimaryKeyRelatedField(
        queryset=Appointment.objects.none(),
        source='patient',
        write_only=True
    )
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Appointment
        fields = ['id', 'doctor', 'patient', 'doctor_id', 'patient_id',
                  'appointment_date', 'duration_minutes', 'reason', 'status', 
                  'status_display', 'prescription', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Dynamiser les querysets pour doctor_id et patient_id
        from AccountApp.models import Doctor, Patient
        self.fields['doctor_id'].queryset = Doctor.objects.all()
        self.fields['patient_id'].queryset = Patient.objects.all()


class AppointmentCreateSerializer(serializers.ModelSerializer):
    """Serializer simplifié pour créer un rendez-vous"""
    
    class Meta:
        model = Appointment
        fields = ['doctor', 'patient', 'appointment_date', 'duration_minutes', 'reason']
    
    def validate(self, data):
        """Validation personnalisée"""
        appointment = Appointment(**data)
        appointment.full_clean()  # Appelle la méthode clean() du modèle
        return data
