from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from .models import Appointment


class DateRangeFilter(admin.SimpleListFilter):
    """
    Filtre personnalisé pour filtrer les rendez-vous par période.
    """
    title = 'Période du rendez-vous'
    parameter_name = 'date_range'
    
    def lookups(self, request, model_admin):
        """Définit les options de filtre"""
        return (
            ('today', "Aujourd'hui"),
            ('week', 'Cette semaine'),
            ('upcoming', 'À venir'),
        )
    
    def queryset(self, request, queryset):
        """Filtre le queryset selon l'option choisie"""
        now = timezone.now()
        
        if self.value() == 'today':
            # Rendez-vous aujourd'hui
            start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
            end_of_day = start_of_day + timedelta(days=1)
            return queryset.filter(
                appointment_date__gte=start_of_day,
                appointment_date__lt=end_of_day
            )
        
        if self.value() == 'week':
            # Rendez-vous de cette semaine (7 prochains jours)
            end_of_week = now + timedelta(days=7)
            return queryset.filter(
                appointment_date__gte=now,
                appointment_date__lt=end_of_week
            )
        
        if self.value() == 'upcoming':
            # Rendez-vous à venir (futurs)
            return queryset.filter(appointment_date__gte=now)
        
        return queryset


class AppointmentInline(admin.StackedInline):
    """
    Inline pour afficher l'historique des rendez-vous dans la fiche du patient.
    """
    model = Appointment
    extra = 0
    can_delete = False
    fields = ('doctor', 'appointment_date', 'duration_minutes', 'status', 'reason')
    readonly_fields = ('doctor', 'appointment_date', 'duration_minutes', 'status', 'reason')
    verbose_name = "Rendez-vous"
    verbose_name_plural = "Historique des rendez-vous"


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    """Configuration Admin pour le modèle Appointment"""
    
    list_display = ('appointment_date', 'get_doctor_name', 'get_patient_name', 'duration_minutes', 'status')
    list_filter = ('status', 'doctor', DateRangeFilter)
    search_fields = (
        'patient__last_name',
        'patient__first_name',
        'patient__national_id',
        'doctor__last_name',
        'doctor__first_name',
        'doctor__license_number'
    )
    ordering = ('-appointment_date',)
    readonly_fields = ('created_at', 'updated_at')
    autocomplete_fields = ('doctor', 'patient')
    
    fieldsets = (
        ('Participants', {
            'fields': ('doctor', 'patient')
        }),
        ('Planification', {
            'fields': ('appointment_date', 'duration_minutes', 'status')
        }),
        ('Dossier', {
            'fields': ('reason', 'prescription')
        }),
        ('Suivi', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    def get_doctor_name(self, obj):
        """Affiche le nom du médecin"""
        return f"Dr. {obj.doctor.last_name}"
    get_doctor_name.short_description = 'Médecin'
    
    def get_patient_name(self, obj):
        """Affiche le nom du patient"""
        return f"{obj.patient.last_name} {obj.patient.first_name}"
    get_patient_name.short_description = 'Patient'
    
    @admin.action(description='Confirmer les rendez-vous sélectionnés')
    def confirm_appointments(self, request, queryset):
        """Action pour confirmer les rendez-vous sélectionnés"""
        updated = queryset.update(status=Appointment.Status.CONFIRMED)
        self.message_user(request, f"{updated} rendez-vous confirmé(s) avec succès.")
    
    @admin.action(description='Annuler les rendez-vous sélectionnés')
    def cancel_appointments(self, request, queryset):
        """Action pour annuler les rendez-vous sélectionnés"""
        updated = queryset.update(status=Appointment.Status.CANCELLED)
        self.message_user(request, f"{updated} rendez-vous annulé(s) avec succès.")
    
    actions = [confirm_appointments, cancel_appointments]
