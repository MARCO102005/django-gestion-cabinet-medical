from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_past_date(value):
    """
    Validator pour s'assurer que la date de naissance est antérieure à aujourd'hui.
    """
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd'hui.")


class User(AbstractUser):
    """
    Modèle utilisateur personnalisé.
    Hérite de AbstractUser sans ajouter de champs supplémentaires.
    Point d'extension du système d'authentification du projet.
    """
    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
    
    def __str__(self):
        return self.username


class Specialty(models.Model):
    """
    Modèle représentant une spécialité médicale.
    Ex: Cardiologie, Dermatologie, Pédiatrie, etc.
    """
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nom de la spécialité"
    )
    
    class Meta:
        verbose_name = "Spécialité"
        verbose_name_plural = "Spécialités"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Doctor(User):
    """
    Modèle représentant un médecin.
    Hérite de User (héritage multi-tables).
    """
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
        verbose_name="Numéro d'inscription à l'ordre",
        help_text="Exactement 6 caractères"
    )
    phone = models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$', "Le numéro de téléphone doit contenir exactement 8 chiffres.")],
        verbose_name="Téléphone"
    )
    specialties = models.ManyToManyField(
        Specialty,
        related_name='doctors',
        verbose_name="Spécialités"
    )
    
    class Meta:
        verbose_name = "Médecin"
        verbose_name_plural = "Médecins"
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"Dr. {self.last_name} {self.first_name}"


class Patient(User):
    """
    Modèle représentant un patient.
    Hérite de User (héritage multi-tables).
    """
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[RegexValidator(r'^\d{8}$', "Le CIN doit contenir exactement 8 chiffres.")],
        verbose_name="Numéro CIN",
        help_text="Exactement 8 chiffres"
    )
    phone = models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$', "Le numéro de téléphone doit contenir exactement 8 chiffres.")],
        verbose_name="Téléphone"
    )
    birth_date = models.DateField(
        validators=[validate_past_date],
        verbose_name="Date de naissance"
    )
    
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.last_name} {self.first_name}"
