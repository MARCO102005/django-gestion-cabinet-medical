from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Appointment
from .forms import AppointmentForm, PrescriptionForm
from AccountApp.models import Doctor


@login_required
def book_appointment(request):
    """Prendre un rendez-vous (Patient seulement)"""
    try:
        patient = request.user.patient
    except:
        messages.error(request, 'Vous devez être connecté en tant que patient.')
        return redirect('login')
    
    # Pré-sélectionner un médecin si passé en paramètre
    doctor_id = request.GET.get('doctor')
    initial_data = {}
    if doctor_id:
        initial_data['doctor'] = doctor_id
    
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            try:
                appointment.full_clean()  # Validation complète incluant clean()
                appointment.save()
                messages.success(request, 'Votre rendez-vous a été créé avec succès !')
                return redirect('patient_dashboard')
            except Exception as e:
                messages.error(request, f'Erreur: {e}')
    else:
        form = AppointmentForm(initial=initial_data)
    
    return render(request, 'appointment/book_appointment.html', {'form': form})


@login_required
def my_appointments(request):
    """Liste des rendez-vous du patient"""
    try:
        patient = request.user.patient
    except:
        messages.error(request, 'Vous devez être connecté en tant que patient.')
        return redirect('login')
    
    upcoming = patient.appointments.filter(
        appointment_date__gte=timezone.now()
    ).order_by('appointment_date')
    
    past = patient.appointments.filter(
        appointment_date__lt=timezone.now()
    ).order_by('-appointment_date')
    
    context = {
        'upcoming_appointments': upcoming,
        'past_appointments': past
    }
    return render(request, 'appointment/my_appointments.html', context)


@login_required
def cancel_appointment(request, pk):
    """Annuler un rendez-vous (Patient)"""
    try:
        patient = request.user.patient
    except:
        messages.error(request, 'Vous devez être connecté en tant que patient.')
        return redirect('login')
    
    appointment = get_object_or_404(Appointment, pk=pk, patient=patient)
    
    # Vérifier si le rendez-vous peut être annulé
    if appointment.status == 'CANCELLED':
        messages.warning(request, 'Ce rendez-vous est déjà annulé.')
    elif appointment.status == 'PENDING':
        appointment.status = 'CANCELLED'
        appointment.save()
        messages.success(request, 'Votre rendez-vous a été annulé.')
    else:
        messages.error(request, 'Ce rendez-vous ne peut plus être annulé.')
    
    return redirect('my_appointments')


@login_required
def doctor_appointments(request):
    """Liste des rendez-vous du médecin"""
    try:
        doctor = request.user.doctor
    except:
        messages.error(request, 'Vous devez être connecté en tant que médecin.')
        return redirect('login')
    
    # Filtre par statut
    status_filter = request.GET.get('status', 'all')
    appointments = doctor.appointments.all()
    
    if status_filter != 'all':
        appointments = appointments.filter(status=status_filter)
    
    # Rendez-vous à venir vs passés
    view_type = request.GET.get('view', 'upcoming')
    if view_type == 'upcoming':
        appointments = appointments.filter(appointment_date__gte=timezone.now())
    elif view_type == 'past':
        appointments = appointments.filter(appointment_date__lt=timezone.now())
    
    appointments = appointments.order_by('-appointment_date')
    
    context = {
        'appointments': appointments,
        'status_filter': status_filter,
        'view_type': view_type
    }
    return render(request, 'appointment/doctor_appointments.html', context)


@login_required
def update_appointment(request, pk):
    """Mettre à jour un rendez-vous (Médecin - ajout prescription, changement statut)"""
    try:
        doctor = request.user.doctor
    except:
        messages.error(request, 'Vous devez être connecté en tant que médecin.')
        return redirect('login')
    
    appointment = get_object_or_404(Appointment, pk=pk, doctor=doctor)
    
    if request.method == 'POST':
        form = PrescriptionForm(request.POST, request.FILES, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Le rendez-vous a été mis à jour avec succès.')
            return redirect('doctor_appointments')
    else:
        form = PrescriptionForm(instance=appointment)
    
    context = {
        'form': form,
        'appointment': appointment
    }
    return render(request, 'appointment/update_appointment.html', context)


@login_required
def confirm_appointment(request, pk):
    """Confirmer un rendez-vous (Médecin)"""
    try:
        doctor = request.user.doctor
    except:
        messages.error(request, 'Vous devez être connecté en tant que médecin.')
        return redirect('login')
    
    appointment = get_object_or_404(Appointment, pk=pk, doctor=doctor)
    
    if appointment.status == 'PENDING':
        appointment.status = 'CONFIRMED'
        appointment.save()
        messages.success(request, 'Le rendez-vous a été confirmé.')
    else:
        messages.warning(request, 'Ce rendez-vous ne peut pas être confirmé.')
    
    return redirect('doctor_appointments')
