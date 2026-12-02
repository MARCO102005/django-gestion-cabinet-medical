from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Doctor, Patient, Specialty
from AppointmentApp.admin import AppointmentInline


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    """Configuration Admin pour le modèle Specialty"""
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """
    Configuration Admin pour le modèle User personnalisé.
    Hérite de UserAdmin pour gérer le mot de passe haché.
    """
    # Ajouter les champs first_name, last_name et email au formulaire de création
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {
            'fields': ('first_name', 'last_name', 'email'),
        }),
    )


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    """Configuration Admin pour le modèle Doctor"""
    list_display = ('last_name', 'first_name', 'license_number', 'phone')
    list_filter = ('specialties',)
    search_fields = ('license_number', 'last_name', 'first_name')  # Requis pour autocomplete_fields
    ordering = ('last_name',)
    filter_horizontal = ('specialties',)
    
    fieldsets = (
        ('Compte', {
            'fields': ('username', 'email')
        }),
        ('Médecin', {
            'fields': ('first_name', 'last_name', 'license_number', 'phone', 'specialties')
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        """
        Rendre license_number non modifiable après la création.
        """
        if obj:  # Modification d'un objet existant
            return ('license_number',)
        return ()


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    """Configuration Admin pour le modèle Patient"""
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')  # Requis pour autocomplete_fields
    ordering = ('last_name',)
    
    # Ajout de l'inline pour l'historique des rendez-vous
    inlines = [AppointmentInline]
    
    fieldsets = (
        ('Compte', {
            'fields': ('username', 'email')
        }),
        ('Patient', {
            'fields': ('first_name', 'last_name', 'national_id', 'phone', 'birth_date')
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        """
        Rendre national_id non modifiable après la création.
        """
        if obj:  # Modification d'un objet existant
            return ('national_id',)
        return ()
