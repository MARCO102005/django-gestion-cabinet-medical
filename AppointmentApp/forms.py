from django import forms
from .models import Appointment
from AccountApp.models import Doctor


class AppointmentForm(forms.ModelForm):
    """Formulaire de prise de rendez-vous"""
    
    class Meta:
        model = Appointment
        fields = ['doctor', 'appointment_date', 'duration_minutes', 'reason']
        widgets = {
            'doctor': forms.Select(attrs={'class': 'form-select'}),
            'appointment_date': forms.DateTimeInput(
                attrs={'class': 'form-control', 'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M'
            ),
            'duration_minutes': forms.NumberInput(attrs={'class': 'form-control', 'value': 30}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Décrivez le motif de votre consultation...'}),
        }
        labels = {
            'doctor': 'Médecin',
            'appointment_date': 'Date et heure du rendez-vous',
            'duration_minutes': 'Durée (minutes)',
            'reason': 'Motif de consultation'
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Afficher les médecins avec leur spécialité
        self.fields['doctor'].queryset = Doctor.objects.all().prefetch_related('specialties')
        self.fields['doctor'].label_from_instance = lambda obj: f"Dr. {obj.last_name} {obj.first_name} - {', '.join([s.name for s in obj.specialties.all()])}"


class PrescriptionForm(forms.ModelForm):
    """Formulaire pour le médecin (ajout prescription et changement de statut)"""
    
    class Meta:
        model = Appointment
        fields = ['status', 'prescription']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
            'prescription': forms.FileInput(attrs={'class': 'form-control', 'accept': '.pdf'}),
        }
        labels = {
            'status': 'Statut du rendez-vous',
            'prescription': 'Ordonnance (PDF)'
        }
