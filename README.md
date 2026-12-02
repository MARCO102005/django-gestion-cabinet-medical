# 🏥 Gestion Cabinet Médical - Django

Application web de gestion des rendez-vous d'un cabinet médical développée avec Django 5.2.

## 🚀 Installation

```bash
# Cloner le repository
git clone https://github.com/MARCO102005/django-gestion-cabinet-medical.git
cd django-gestion-cabinet-medical

# Créer l'environnement virtuel
python -m venv env

# Activer l'environnement virtuel
# Windows PowerShell
.\env\Scripts\Activate.ps1
# Windows CMD
env\Scripts\activate.bat
# Linux/Mac
source env/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver
```

## 🌐 Accès

- **Admin** : http://127.0.0.1:8000/admin/
- **API** : http://127.0.0.1:8000/api/
- **Front** : http://127.0.0.1:8000/

## ✨ Fonctionnalités

- Gestion des médecins et patients
- Prise de rendez-vous en ligne
- Dashboard admin personnalisé
- API REST complète
- Gestion des spécialités médicales
- Upload d'ordonnances (PDF)

## 📚 Technologies

- Django 5.2
- Django REST Framework
- SQLite (dev) / PostgreSQL (prod)
- Bootstrap 5

## 📄 Licence

Projet académique - Framework Django 2026-2027
