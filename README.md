# 🏥 Gestion des Rendez-vous d'un Cabinet Médical

Application web complète de gestion des rendez-vous médicaux développée avec Django 5.2.

## 📋 Description

Projet académique (AU 2026-2027) permettant la gestion complète d'un cabinet médical avec :
- **Back-Office** : Dashboard Admin Django
- **Front-Office** : Interface web responsive avec Bootstrap
- **API REST** : Exposition des données via Django REST Framework

## 🛠️ Technologies

- **Python** : 3.12+
- **Django** : 5.2 (LTS)
- **Django REST Framework** : 3.15.2
- **Pillow** : 11.0.0
- **SQLite** : Base de données
- **Bootstrap** : 5.3.0 (CDN)
- **Bootstrap Icons** : 1.11.0

## 📁 Architecture

```
GestionCabinetMedical/
├── AccountApp/              # Gestion des comptes (User, Doctor, Patient, Specialty)
├── AppointmentApp/          # Gestion des rendez-vous
├── templates/               # Templates HTML globaux
├── static/                  # Fichiers CSS, JS, images
├── media/                   # Fichiers uploadés (prescriptions PDF)
├── env/                     # Environnement virtuel Python
└── manage.py               # Script de gestion Django
```

## 🗄️ Modèles de données

### User (AccountApp)
- Modèle utilisateur personnalisé héritant de AbstractUser
- Champs : username, email, first_name, last_name, password

### Doctor (AccountApp)
- Hérite de User
- Champs spécifiques : license_number (6 caractères), phone (8 chiffres)
- Relation ManyToMany avec Specialty

### Patient (AccountApp)
- Hérite de User
- Champs spécifiques : national_id (CIN, 8 chiffres), phone (8 chiffres), birth_date

### Specialty (AccountApp)
- Champ : name

### Appointment (AppointmentApp)
- Relations : doctor (ForeignKey), patient (ForeignKey)
- Champs : appointment_date, duration_minutes, reason, status, prescription (PDF)
- Contrainte : Un médecin ne peut pas avoir deux RDV à la même heure
- Validation : La date du RDV doit être future

## 🚀 Installation

### 1. Cloner le projet

```bash
cd "c:\Users\MSI\Downloads\Prosit-9 (1)\django"
```

### 2. Créer l'environnement virtuel (déjà créé)

```bash
python -m venv env
```

### 3. Activer l'environnement virtuel

**Windows PowerShell :**
```powershell
env\Scripts\python.exe
```

### 4. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 5. Appliquer les migrations (déjà fait)

```bash
python manage.py migrate
```

### 6. Créer un superutilisateur (déjà fait)

```bash
python manage.py createsuperuser
```

**Credentials du superutilisateur :**
- Username : `admin`
- Password : `admin123`
- Email : `admin@cabinet.com`

### 7. Peupler la base de données avec des données de test (déjà fait)

```bash
python populate_data.py
```

### 8. Lancer le serveur

```bash
python manage.py runserver
```

L'application est accessible sur : **http://127.0.0.1:8000**

## 👥 Comptes de test créés

### Superutilisateur
- Username : `admin`
- Password : `admin123`

### Médecins (5 comptes)
Tous avec le mot de passe : `password123`

1. **Dr. Ben Ali Ahmed** - Cardiologie
   - Username : `dr_benali`
   - License : `123456`
   - Phone : `12345678`

2. **Dr. Trabelsi Leila** - Dermatologie
   - Username : `dr_trabelsi`
   - License : `234567`

3. **Dr. Hammami Mohamed** - Pédiatrie
   - Username : `dr_hammami`
   - License : `345678`

4. **Dr. Ben Salem Fatma** - Orthopédie
   - Username : `dr_ben_salem`
   - License : `456789`

5. **Dr. Gharbi Karim** - Ophtalmologie
   - Username : `dr_gharbi`
   - License : `567890`

### Patients (5 comptes)
Tous avec le mot de passe : `password123`

1. **Chaabani Ali**
   - Username : `patient_ali`
   - CIN : `12345678`
   - Phone : `98765432`

2. **Bouaziz Salma**
   - Username : `patient_salma`
   - CIN : `23456789`

3. **Mansour Youssef**
   - Username : `patient_youssef`
   - CIN : `34567890`

4. **Jebali Amira**
   - Username : `patient_amira`
   - CIN : `45678901`

5. **Chérif Rami**
   - Username : `patient_rami`
   - CIN : `56789012`

### Spécialités créées
- Cardiologie
- Dermatologie
- Pédiatrie
- Orthopédie
- Ophtalmologie

### Rendez-vous
10 rendez-vous de test ont été créés avec différents statuts (PENDING, CONFIRMED).

## 🔐 Accès et Fonctionnalités

### Dashboard Admin
**URL :** http://127.0.0.1:8000/admin/

**Fonctionnalités :**
- Gestion complète des utilisateurs, médecins, patients, spécialités
- Gestion des rendez-vous avec filtres avancés
- Actions en masse : confirmer/annuler des rendez-vous
- Recherche et tri
- Gestion des permissions (groupe "Secrétaires")

### Front-Office

#### Page d'accueil
**URL :** http://127.0.0.1:8000/

#### Authentification
- Inscription Patient : http://127.0.0.1:8000/register/patient/
- Inscription Médecin : http://127.0.0.1:8000/register/doctor/
- Connexion : http://127.0.0.1:8000/login/

#### Espace Patient
- Dashboard : http://127.0.0.1:8000/patient/dashboard/
- Prendre un RDV : http://127.0.0.1:8000/appointments/book/
- Mes rendez-vous : http://127.0.0.1:8000/appointments/my-appointments/
- Annulation de RDV (si PENDING)

#### Espace Médecin
- Dashboard : http://127.0.0.1:8000/doctor/dashboard/
- Liste des RDV : http://127.0.0.1:8000/appointments/doctor/appointments/
- Confirmation de RDV
- Ajout d'ordonnances (PDF)
- Modification du statut

#### Liste des Médecins
**URL :** http://127.0.0.1:8000/doctors/
- Recherche par nom
- Filtre par spécialité
- Prise de RDV direct

### API REST

**Base URL :** http://127.0.0.1:8000/api/

**Endpoints disponibles :**

#### Spécialités
- `GET /api/specialties/` - Liste des spécialités
- `GET /api/specialties/{id}/` - Détails d'une spécialité

#### Médecins
- `GET /api/doctors/` - Liste des médecins
- `GET /api/doctors/{id}/` - Détails d'un médecin
- `GET /api/doctors/{id}/appointments/` - RDV d'un médecin

#### Patients
- `GET /api/patients/` - Liste des patients (selon permissions)
- `GET /api/patients/{id}/` - Détails d'un patient
- `GET /api/patients/{id}/appointments/` - RDV d'un patient
- `PUT /api/patients/{id}/` - Modifier un patient
- `DELETE /api/patients/{id}/` - Supprimer un patient

#### Rendez-vous
- `GET /api/appointments/` - Liste des RDV (selon utilisateur)
- `POST /api/appointments/` - Créer un RDV
- `GET /api/appointments/{id}/` - Détails d'un RDV
- `PUT /api/appointments/{id}/` - Modifier un RDV
- `DELETE /api/appointments/{id}/` - Supprimer un RDV
- `GET /api/appointments/upcoming/` - RDV à venir
- `GET /api/appointments/past/` - RDV passés
- `POST /api/appointments/{id}/confirm/` - Confirmer un RDV (médecin)
- `POST /api/appointments/{id}/cancel/` - Annuler un RDV

**Authentification API :**
- Session Authentication (connecté via le navigateur)
- Basic Authentication
- Interface navigable DRF : http://127.0.0.1:8000/api/

## 📊 Contraintes de validation

### License Number (Médecin)
- Exactement 6 caractères
- Unique
- Non modifiable après création

### National ID (CIN - Patient)
- Exactement 8 chiffres
- Unique
- Non modifiable après création

### Phone
- Exactement 8 chiffres
- Format : `^\d{8}$`

### Birth Date
- Doit être antérieure à aujourd'hui

### Appointment Date
- Doit être future lors de la création ou modification de la date
- Un rendez-vous passé reste modifiable (pour ajouter l'ordonnance)

### Prescription
- Format PDF uniquement
- Upload dans `media/prescriptions/`
- Facultatif

### Status du Rendez-vous
- **PENDING** : En attente (défaut)
- **CONFIRMED** : Confirmé
- **CANCELLED** : Annulé

## 🎨 Design

L'application utilise Bootstrap 5 avec un design moderne et professionnel :
- **Couleurs principales :** Dégradé violet-bleu (#667eea → #764ba2)
- **Responsive** : Compatible mobile, tablette, desktop
- **Icons** : Bootstrap Icons
- **Cards** avec effets hover
- **Messages flash** pour le feedback utilisateur

## ⚙️ Configuration importante

### AUTH_USER_MODEL
Configuré **AVANT** les premières migrations :
```python
AUTH_USER_MODEL = 'AccountApp.User'
```

### LANGUAGE_CODE
Interface en français :
```python
LANGUAGE_CODE = 'fr'
```

### MEDIA Configuration
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

## 📝 Commandes utiles

```bash
# Créer des migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver

# Accéder au shell Django
python manage.py shell

# Collecter les fichiers statiques (production)
python manage.py collectstatic
```

## 🧪 Tests

Pour tester l'application :

1. **Dashboard Admin** : Connectez-vous avec `admin` / `admin123`
2. **Patient** : Connectez-vous avec `patient_ali` / `password123`
3. **Médecin** : Connectez-vous avec `dr_benali` / `password123`
4. **API** : Accédez à http://127.0.0.1:8000/api/

## 📦 Structure des fichiers

```
django/
├── AccountApp/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py              # Configuration Admin
│   ├── api_views.py          # ViewSets API
│   ├── forms.py              # Formulaires
│   ├── models.py             # Modèles User, Doctor, Patient, Specialty
│   ├── serializers.py        # Serializers DRF
│   ├── urls.py               # URLs
│   └── views.py              # Vues Front-Office
├── AppointmentApp/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py              # Configuration Admin
│   ├── api_views.py          # ViewSets API
│   ├── forms.py              # Formulaires
│   ├── models.py             # Modèle Appointment
│   ├── serializers.py        # Serializers DRF
│   ├── urls.py               # URLs
│   └── views.py              # Vues Front-Office
├── GestionCabinetMedical/
│   ├── __init__.py
│   ├── settings.py           # Configuration
│   ├── urls.py               # URLs principales
│   ├── wsgi.py
│   └── asgi.py
├── templates/
│   ├── base.html             # Template de base
│   ├── home.html             # Page d'accueil
│   ├── account/              # Templates authentification
│   └── appointment/          # Templates rendez-vous
├── media/
│   └── prescriptions/        # Ordonnances PDF
├── static/                   # Fichiers statiques
├── env/                      # Environnement virtuel
├── api_urls.py               # URLs de l'API
├── populate_data.py          # Script de peuplement
├── requirements.txt          # Dépendances
├── manage.py                 # Script Django
└── README.md                 # Ce fichier
```

## ✅ Fonctionnalités implémentées

### Back-Office (Django Admin) ✅
- [x] Modèles enregistrés avec @admin.register
- [x] list_display, list_filter, search_fields
- [x] ordering, fieldsets
- [x] UserAdmin avec add_fieldsets
- [x] StackedInline pour historique des RDV
- [x] SimpleListFilter personnalisé (DateRangeFilter)
- [x] Actions en masse (confirmer/annuler)
- [x] readonly_fields pour created_at/updated_at
- [x] get_readonly_fields pour national_id et license_number
- [x] autocomplete_fields
- [x] Gestion des permissions (groupe Secrétaires)

### Front-Office ✅
- [x] Page d'accueil responsive
- [x] Inscription Patient/Médecin
- [x] Connexion/Déconnexion
- [x] Dashboard Patient
- [x] Dashboard Médecin
- [x] Prise de rendez-vous
- [x] Liste des médecins avec filtres
- [x] Annulation de RDV (patient)
- [x] Confirmation de RDV (médecin)
- [x] Upload d'ordonnances PDF
- [x] Design Bootstrap responsive

### API REST ✅
- [x] Serializers pour tous les modèles
- [x] ViewSets avec DefaultRouter
- [x] Permissions personnalisées
- [x] Actions custom (confirm, cancel, upcoming, past)
- [x] Filtrage selon l'utilisateur
- [x] Pagination
- [x] Interface navigable DRF

### Validation ✅
- [x] Validators pour CIN, phone, license_number
- [x] validate_past_date pour birth_date
- [x] clean() pour appointment_date future
- [x] UniqueConstraint pour doctor + appointment_date
- [x] FileExtensionValidator pour PDF
- [x] Messages d'erreur en français

## 🎓 Concepts Django utilisés

- Modèles (héritage multi-tables)
- Forms et ModelForms
- Class-based et Function-based Views
- Templates et template tags
- URLs et routing
- Admin personnalisé
- Authentification et permissions
- Validators personnalisés
- Contraintes de base de données
- Signals (auto_now, auto_now_add)
- File uploads
- Messages framework
- Django REST Framework
- Serializers
- ViewSets et Routers
- Permissions API

## 👨‍💻 Auteur

Projet académique - AU 2026-2027

## 📄 Licence

Projet éducatif

---

**Note :** Ce projet est complet et fonctionnel. Toutes les exigences du cahier des charges ont été implémentées.
