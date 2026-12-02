"""
Script pour peupler la base de données avec des données de test.
Exécuter avec: python manage.py shell < populate_data.py
ou: python populate_data.py
"""
import os
import django
from datetime import datetime, timedelta

# Configuration de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'GestionCabinetMedical.settings')
django.setup()

from django.utils import timezone
from AccountApp.models import User, Doctor, Patient, Specialty
from AppointmentApp.models import Appointment


def populate():
    """Peuple la base de données avec des données de test"""
    
    print("=== Début du peuplement de la base de données ===\n")
    
    # 1. Créer les spécialités
    print("1. Création des spécialités...")
    specialties_data = [
        "Cardiologie",
        "Dermatologie",
        "Pédiatrie",
        "Orthopédie",
        "Ophtalmologie"
    ]
    
    specialties = []
    for name in specialties_data:
        specialty, created = Specialty.objects.get_or_create(name=name)
        specialties.append(specialty)
        if created:
            print(f"   ✓ Spécialité créée: {name}")
        else:
            print(f"   - Spécialité existante: {name}")
    
    # 2. Créer les médecins
    print("\n2. Création des médecins...")
    doctors_data = [
        {
            'username': 'dr_benali',
            'email': 'benali@cabinet.com',
            'first_name': 'Ahmed',
            'last_name': 'Ben Ali',
            'license_number': '123456',
            'phone': '12345678',
            'specialties': [0]  # Cardiologie
        },
        {
            'username': 'dr_trabelsi',
            'email': 'trabelsi@cabinet.com',
            'first_name': 'Leila',
            'last_name': 'Trabelsi',
            'license_number': '234567',
            'phone': '23456789',
            'specialties': [1]  # Dermatologie
        },
        {
            'username': 'dr_hammami',
            'email': 'hammami@cabinet.com',
            'first_name': 'Mohamed',
            'last_name': 'Hammami',
            'license_number': '345678',
            'phone': '34567890',
            'specialties': [2]  # Pédiatrie
        },
        {
            'username': 'dr_ben_salem',
            'email': 'bensalem@cabinet.com',
            'first_name': 'Fatma',
            'last_name': 'Ben Salem',
            'license_number': '456789',
            'phone': '45678901',
            'specialties': [3]  # Orthopédie
        },
        {
            'username': 'dr_gharbi',
            'email': 'gharbi@cabinet.com',
            'first_name': 'Karim',
            'last_name': 'Gharbi',
            'license_number': '567890',
            'phone': '56789012',
            'specialties': [4]  # Ophtalmologie
        }
    ]
    
    doctors = []
    for data in doctors_data:
        try:
            doctor = Doctor.objects.get(license_number=data['license_number'])
            print(f"   - Médecin existant: Dr. {data['last_name']}")
        except Doctor.DoesNotExist:
            doctor = Doctor.objects.create_user(
                username=data['username'],
                email=data['email'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                password='password123',
                license_number=data['license_number'],
                phone=data['phone']
            )
            # Ajouter les spécialités
            for spec_index in data['specialties']:
                doctor.specialties.add(specialties[spec_index])
            print(f"   ✓ Médecin créé: Dr. {data['last_name']}")
        doctors.append(doctor)
    
    # 3. Créer les patients
    print("\n3. Création des patients...")
    patients_data = [
        {
            'username': 'patient_ali',
            'email': 'ali@email.com',
            'first_name': 'Ali',
            'last_name': 'Chaabani',
            'national_id': '12345678',
            'phone': '98765432',
            'birth_date': '1990-05-15'
        },
        {
            'username': 'patient_salma',
            'email': 'salma@email.com',
            'first_name': 'Salma',
            'last_name': 'Bouaziz',
            'national_id': '23456789',
            'phone': '98765431',
            'birth_date': '1985-08-20'
        },
        {
            'username': 'patient_youssef',
            'email': 'youssef@email.com',
            'first_name': 'Youssef',
            'last_name': 'Mansour',
            'national_id': '34567890',
            'phone': '98765430',
            'birth_date': '1995-03-10'
        },
        {
            'username': 'patient_amira',
            'email': 'amira@email.com',
            'first_name': 'Amira',
            'last_name': 'Jebali',
            'national_id': '45678901',
            'phone': '98765429',
            'birth_date': '1988-12-25'
        },
        {
            'username': 'patient_rami',
            'email': 'rami@email.com',
            'first_name': 'Rami',
            'last_name': 'Chérif',
            'national_id': '56789012',
            'phone': '98765428',
            'birth_date': '1992-07-30'
        }
    ]
    
    patients = []
    for data in patients_data:
        try:
            patient = Patient.objects.get(national_id=data['national_id'])
            print(f"   - Patient existant: {data['last_name']} {data['first_name']}")
        except Patient.DoesNotExist:
            patient = Patient.objects.create_user(
                username=data['username'],
                email=data['email'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                password='password123',
                national_id=data['national_id'],
                phone=data['phone'],
                birth_date=data['birth_date']
            )
            print(f"   ✓ Patient créé: {data['last_name']} {data['first_name']}")
        patients.append(patient)
    
    # 4. Créer les rendez-vous
    print("\n4. Création des rendez-vous...")
    base_date = timezone.now() + timedelta(days=1)
    
    appointments_data = [
        {
            'doctor': 0,
            'patient': 0,
            'days_offset': 1,
            'hour': 9,
            'reason': 'Consultation cardiologique de routine',
            'status': 'CONFIRMED'
        },
        {
            'doctor': 1,
            'patient': 1,
            'days_offset': 1,
            'hour': 10,
            'reason': 'Problème de peau - eczéma',
            'status': 'PENDING'
        },
        {
            'doctor': 2,
            'patient': 2,
            'days_offset': 2,
            'hour': 11,
            'reason': 'Vaccination enfant',
            'status': 'CONFIRMED'
        },
        {
            'doctor': 3,
            'patient': 3,
            'days_offset': 2,
            'hour': 14,
            'reason': 'Douleur au genou',
            'status': 'PENDING'
        },
        {
            'doctor': 4,
            'patient': 4,
            'days_offset': 3,
            'hour': 15,
            'reason': 'Examen de la vue',
            'status': 'CONFIRMED'
        },
        {
            'doctor': 0,
            'patient': 1,
            'days_offset': 4,
            'hour': 9,
            'reason': 'Suivi cardiaque',
            'status': 'PENDING'
        },
        {
            'doctor': 1,
            'patient': 2,
            'days_offset': 5,
            'hour': 10,
            'reason': 'Consultation dermatologique',
            'status': 'CONFIRMED'
        },
        {
            'doctor': 2,
            'patient': 3,
            'days_offset': 5,
            'hour': 11,
            'reason': 'Contrôle pédiatrique',
            'status': 'PENDING'
        },
        {
            'doctor': 3,
            'patient': 4,
            'days_offset': 6,
            'hour': 14,
            'reason': 'Suivi fracture',
            'status': 'CONFIRMED'
        },
        {
            'doctor': 4,
            'patient': 0,
            'days_offset': 7,
            'hour': 16,
            'reason': 'Problème de vision',
            'status': 'PENDING'
        }
    ]
    
    appointments_created = 0
    for data in appointments_data:
        appointment_date = base_date + timedelta(days=data['days_offset'])
        appointment_date = appointment_date.replace(hour=data['hour'], minute=0, second=0, microsecond=0)
        
        # Vérifier si un rendez-vous similaire existe déjà
        exists = Appointment.objects.filter(
            doctor=doctors[data['doctor']],
            appointment_date=appointment_date
        ).exists()
        
        if not exists:
            appointment = Appointment.objects.create(
                doctor=doctors[data['doctor']],
                patient=patients[data['patient']],
                appointment_date=appointment_date,
                duration_minutes=30,
                reason=data['reason'],
                status=data['status']
            )
            appointments_created += 1
            print(f"   ✓ Rendez-vous créé: {appointment.patient.last_name} - Dr. {appointment.doctor.last_name} - {appointment_date.strftime('%d/%m/%Y %H:%M')}")
        else:
            print(f"   - Rendez-vous existant à cette date")
    
    print(f"\n=== Peuplement terminé ===")
    print(f"Total: {len(specialties)} spécialités, {len(doctors)} médecins, {len(patients)} patients, {appointments_created} rendez-vous créés")


if __name__ == '__main__':
    populate()
