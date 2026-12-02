from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


class Appointment(models.Model):
    """
    Modèle représentant un rendez-vous médical.
    Relie un médecin (Doctor) à un patient (Patient).
    """
    
    class Status(models.TextChoices):
        """Choix de statut pour un rendez-vous"""
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'
    
    # Relations
    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments',
        verbose_name="Médecin"
    )
    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE,
        related_name='appointments',
        verbose_name="Patient"
    )
    
    # Informations du rendez-vous
    appointment_date = models.DateTimeField(
        verbose_name="Date et heure du rendez-vous"
    )
    duration_minutes = models.PositiveIntegerField(
        default=30,
        verbose_name="Durée (minutes)"
    )
    reason = models.TextField(
        verbose_name="Motif de consultation"
    )
    
    # Statut et prescription
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="Statut"
    )
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
        verbose_name="Ordonnance (PDF)",
        help_text="Fichier PDF uniquement"
    )
    
    # Timestamps automatiques
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date de création"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Dernière modification"
    )
    
    class Meta:
        verbose_name = "Rendez-vous"
        verbose_name_plural = "Rendez-vous"
        ordering = ['appointment_date']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date',
                violation_error_message="Ce médecin a déjà un rendez-vous à cette date et heure."
            )
        ]
    
    def clean(self):
        """
        Validation personnalisée : la date du rendez-vous doit être future.
        Cette règle s'applique à la création ou lorsque la date est modifiée.
        Un rendez-vous passé reste modifiable (pour ajouter l'ordonnance par exemple).
        """
        super().clean()
        
        # Vérifier si c'est une création ou si la date a été modifiée
        if self.pk:  # Objet existant
            try:
                old_appointment = Appointment.objects.get(pk=self.pk)
                # Si la date n'a pas changé, pas de validation
                if old_appointment.appointment_date == self.appointment_date:
                    return
            except Appointment.DoesNotExist:
                pass
        
        # Validation : la date doit être future
        if self.appointment_date and self.appointment_date <= timezone.now():
            raise ValidationError({
                'appointment_date': "La date du rendez-vous doit être postérieure à la date et l'heure actuelles."
            })
    
    def __str__(self):
        return f"{self.patient.last_name} {self.patient.first_name} - Dr. {self.doctor.last_name} - {self.appointment_date.strftime('%d/%m/%Y %H:%M')}"
