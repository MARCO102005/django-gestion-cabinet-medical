from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from .models import Doctor, Patient, Specialty
from .forms import PatientRegistrationForm, DoctorRegistrationForm, LoginForm
from AppointmentApp.models import Appointment


def home(request):
    """Page d'accueil"""
    specialties = Specialty.objects.all()
    
    # Statistiques
    stats = {
        'doctors': Doctor.objects.count(),
        'patients': Patient.objects.count(),
        'appointments': Appointment.objects.count(),
        'specialties': Specialty.objects.count(),
    }
    
    context = {
        'specialties': specialties,
        'stats': stats
    }
    return render(request, 'home.html', context)


def register_patient(request):
    """Inscription d'un nouveau patient"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Votre compte patient a été créé avec succès !')
            return redirect('patient_dashboard')
    else:
        form = PatientRegistrationForm()
    
    return render(request, 'account/register_patient.html', {'form': form})


def register_doctor(request):
    """Inscription d'un nouveau médecin"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = DoctorRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Votre compte médecin a été créé avec succès !')
            return redirect('doctor_dashboard')
    else:
        form = DoctorRegistrationForm()
    
    return render(request, 'account/register_doctor.html', {'form': form})


def user_login(request):
    """Connexion d'un utilisateur"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Bienvenue, {user.get_full_name() or user.username} !')
                
                # Rediriger selon le type d'utilisateur
                try:
                    if hasattr(user, 'doctor'):
                        return redirect('doctor_dashboard')
                    elif hasattr(user, 'patient'):
                        return redirect('patient_dashboard')
                except:
                    pass
                
                return redirect('home')
            else:
                messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    else:
        form = LoginForm()
    
    return render(request, 'account/login.html', {'form': form})


def user_logout(request):
    """Déconnexion de l'utilisateur"""
    logout(request)
    messages.info(request, 'Vous avez été déconnecté avec succès.')
    return redirect('home')


def doctors_list(request):
    """Liste des médecins avec filtre par spécialité"""
    doctors = Doctor.objects.all().prefetch_related('specialties')
    specialties = Specialty.objects.all()
    
    # Filtrer par spécialité si spécifié
    specialty_id = request.GET.get('specialty')
    if specialty_id:
        doctors = doctors.filter(specialties__id=specialty_id)
    
    # Recherche par nom
    search_query = request.GET.get('search')
    if search_query:
        doctors = doctors.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(license_number__icontains=search_query)
        )
    
    context = {
        'doctors': doctors,
        'specialties': specialties,
        'selected_specialty': specialty_id,
        'search_query': search_query
    }
    return render(request, 'account/doctors_list.html', context)


def doctor_detail(request, pk):
    """Détails d'un médecin"""
    doctor = get_object_or_404(Doctor, pk=pk)
    specialties = doctor.specialties.all()
    
    context = {
        'doctor': doctor,
        'specialties': specialties
    }
    return render(request, 'account/doctor_detail.html', context)


@login_required
def patient_dashboard(request):
    """Tableau de bord du patient"""
    try:
        patient = request.user.patient
    except:
        messages.error(request, 'Vous n\'êtes pas enregistré comme patient.')
        return redirect('home')
    
    # Rendez-vous à venir
    upcoming_appointments = patient.appointments.filter(
        appointment_date__gte=timezone.now(),
        status__in=['PENDING', 'CONFIRMED']
    ).order_by('appointment_date')[:5]
    
    # Historique des rendez-vous
    past_appointments = patient.appointments.filter(
        appointment_date__lt=timezone.now()
    ).order_by('-appointment_date')[:10]
    
    context = {
        'patient': patient,
        'upcoming_appointments': upcoming_appointments,
        'past_appointments': past_appointments
    }
    return render(request, 'account/patient_dashboard.html', context)


@login_required
def doctor_dashboard(request):
    """Tableau de bord du médecin"""
    try:
        doctor = request.user.doctor
    except:
        messages.error(request, 'Vous n\'êtes pas enregistré comme médecin.')
        return redirect('home')
    
    from django.utils import timezone
    
    # Rendez-vous à venir
    upcoming_appointments = doctor.appointments.filter(
        appointment_date__gte=timezone.now(),
        status__in=['PENDING', 'CONFIRMED']
    ).order_by('appointment_date')
    
    # Rendez-vous du jour
    today = timezone.now().date()
    today_start = timezone.make_aware(timezone.datetime.combine(today, timezone.datetime.min.time()))
    today_end = today_start + timezone.timedelta(days=1)
    
    today_appointments = doctor.appointments.filter(
        appointment_date__gte=today_start,
        appointment_date__lt=today_end
    ).order_by('appointment_date')
    
    context = {
        'doctor': doctor,
        'upcoming_appointments': upcoming_appointments,
        'today_appointments': today_appointments
    }
    return render(request, 'account/doctor_dashboard.html', context)
