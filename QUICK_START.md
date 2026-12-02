# ⚡ Guide de démarrage rapide

## 🚀 Lancement du serveur

```bash
cd "c:\Users\MSI\Downloads\Prosit-9 (1)\django"
env\Scripts\python.exe manage.py runserver
```

**L'application est accessible sur :** http://127.0.0.1:8000

---

## 🔑 Comptes de test

### Superutilisateur (Admin)
```
Username: admin
Password: admin123
URL: http://127.0.0.1:8000/admin/
```

### Patient
```
Username: patient_ali
Password: password123
URL: http://127.0.0.1:8000/login/
```

### Médecin
```
Username: dr_benali
Password: password123
URL: http://127.0.0.1:8000/login/
```

---

## 🎯 Test rapide - Scénario complet

### 1. Dashboard Admin (2 minutes)
1. Aller sur http://127.0.0.1:8000/admin/
2. Se connecter avec `admin` / `admin123`
3. Cliquer sur "Rendez-vous"
4. Tester les filtres (Statut, Médecin, Date)
5. Tester la recherche (nom patient ou médecin)
6. Sélectionner un RDV et tester l'action "Confirmer"

### 2. Espace Patient (3 minutes)
1. Se déconnecter (ou ouvrir navigation privée)
2. Aller sur http://127.0.0.1:8000/login/
3. Se connecter avec `patient_ali` / `password123`
4. Cliquer sur "Prendre RDV"
5. Remplir le formulaire :
   - Médecin : Dr. Ben Ali Ahmed
   - Date : Choisir une date future (ex: demain à 14h00)
   - Motif : "Test de rendez-vous"
6. Cliquer sur "Réserver"
7. Retourner au dashboard pour voir le RDV

### 3. Espace Médecin (3 minutes)
1. Se déconnecter
2. Se connecter avec `dr_benali` / `password123`
3. Voir le dashboard médecin
4. Cliquer sur "Tous les RDV"
5. Trouver un RDV en attente
6. Cliquer sur "Confirmer"
7. Cliquer sur "Modifier" et ajouter une prescription (créer un fichier PDF test)

### 4. API REST (2 minutes)
1. Aller sur http://127.0.0.1:8000/api/
2. Cliquer sur "doctors"
3. Voir la liste des médecins
4. Cliquer sur "appointments"
5. Se connecter si demandé
6. Voir ses rendez-vous
7. Tester l'endpoint "upcoming"

---

## 🧪 Tests de validation

### Test 1 : Date passée (doit échouer)
1. Se connecter comme patient
2. Prendre un RDV avec une date passée
3. **Résultat attendu :** Message d'erreur "La date du rendez-vous doit être postérieure..."

### Test 2 : Médecin occupé (doit échouer)
1. Admin : Noter la date/heure d'un RDV existant
2. Patient : Essayer de créer un RDV à la même date/heure avec le même médecin
3. **Résultat attendu :** Message d'erreur "Ce médecin a déjà un rendez-vous..."

### Test 3 : CIN invalide (doit échouer)
1. Aller sur http://127.0.0.1:8000/register/patient/
2. Entrer un CIN avec des lettres ou moins de 8 chiffres
3. **Résultat attendu :** Message d'erreur "Le CIN doit contenir exactement 8 chiffres"

### Test 4 : PDF uniquement (doit échouer)
1. Se connecter comme médecin
2. Modifier un RDV
3. Essayer d'uploader un fichier .jpg ou .txt
4. **Résultat attendu :** Erreur "Extension de fichier non autorisée"

---

## 📊 Vérification des données

### Vérifier les spécialités
```bash
env\Scripts\python.exe manage.py shell
```

```python
from AccountApp.models import Specialty
print(Specialty.objects.count())  # Doit afficher 5
for s in Specialty.objects.all():
    print(s.name)
```

### Vérifier les médecins
```python
from AccountApp.models import Doctor
print(Doctor.objects.count())  # Doit afficher 5
for d in Doctor.objects.all():
    print(f"{d.full_name} - {d.license_number}")
```

### Vérifier les patients
```python
from AccountApp.models import Patient
print(Patient.objects.count())  # Doit afficher 5
for p in Patient.objects.all():
    print(f"{p} - CIN: {p.national_id}")
```

### Vérifier les rendez-vous
```python
from AppointmentApp.models import Appointment
print(Appointment.objects.count())  # Doit afficher 10
for a in Appointment.objects.all()[:3]:
    print(f"{a.patient} - {a.doctor} - {a.appointment_date}")
```

---

## 🔧 Commandes de maintenance

### Réinitialiser la base de données
```bash
# Supprimer la base de données
del db.sqlite3

# Supprimer les migrations (sauf __init__.py)
del AccountApp\migrations\0001_initial.py
del AppointmentApp\migrations\0001_initial.py

# Recréer les migrations
env\Scripts\python.exe manage.py makemigrations AccountApp AppointmentApp
env\Scripts\python.exe manage.py migrate

# Recréer le superutilisateur
$env:DJANGO_SUPERUSER_PASSWORD='admin123'; $env:DJANGO_SUPERUSER_USERNAME='admin'; $env:DJANGO_SUPERUSER_EMAIL='admin@cabinet.com'; env\Scripts\python.exe manage.py createsuperuser --noinput

# Repeupler les données
env\Scripts\python.exe populate_data.py
```

### Créer plus de données de test
```bash
env\Scripts\python.exe populate_data.py
```
(Le script vérifie les doublons, vous pouvez le relancer sans problème)

### Collecter les fichiers statiques (pour production)
```bash
env\Scripts\python.exe manage.py collectstatic
```

---

## 🌐 URLs importantes

| Page | URL | Accès |
|------|-----|-------|
| Accueil | http://127.0.0.1:8000/ | Public |
| Admin | http://127.0.0.1:8000/admin/ | Admin |
| Connexion | http://127.0.0.1:8000/login/ | Public |
| Inscription Patient | http://127.0.0.1:8000/register/patient/ | Public |
| Inscription Médecin | http://127.0.0.1:8000/register/doctor/ | Public |
| Dashboard Patient | http://127.0.0.1:8000/patient/dashboard/ | Patient |
| Dashboard Médecin | http://127.0.0.1:8000/doctor/dashboard/ | Médecin |
| Liste Médecins | http://127.0.0.1:8000/doctors/ | Public |
| Prendre RDV | http://127.0.0.1:8000/appointments/book/ | Patient |
| API Racine | http://127.0.0.1:8000/api/ | Authentifié |
| API Spécialités | http://127.0.0.1:8000/api/specialties/ | Public |
| API Médecins | http://127.0.0.1:8000/api/doctors/ | Public |
| API Rendez-vous | http://127.0.0.1:8000/api/appointments/ | Authentifié |

---

## 🎨 Captures de fonctionnalités

### Page d'accueil
- Hero section avec gradient violet
- 3 services présentés
- Liste des spécialités
- Statistiques en temps réel

### Dashboard Admin
- Filtres avancés (statut, médecin, date)
- Recherche intelligente
- Actions en masse
- Interface en français

### Dashboard Patient
- RDV à venir
- Historique
- Bouton "Prendre RDV"
- Téléchargement ordonnances

### Dashboard Médecin
- RDV du jour
- RDV à venir
- Confirmation/Modification
- Upload ordonnances

### API REST
- Interface navigable
- Documentation automatique
- Authentification intégrée
- Réponses JSON

---

## ⚠️ Dépannage

### Le serveur ne démarre pas
```bash
# Vérifier que le port 8000 n'est pas utilisé
netstat -ano | findstr :8000

# Si occupé, utiliser un autre port
env\Scripts\python.exe manage.py runserver 8080
```

### Erreur "Module not found"
```bash
# Réinstaller les dépendances
env\Scripts\pip.exe install -r requirements.txt
```

### Erreur de migration
```bash
# Appliquer les migrations
env\Scripts\python.exe manage.py migrate
```

### Impossible de se connecter
```bash
# Recréer le superutilisateur
env\Scripts\python.exe manage.py createsuperuser
```

### Les fichiers media ne s'affichent pas
Vérifier que `MEDIA_URL` et `MEDIA_ROOT` sont configurés dans `settings.py` et que les URLs incluent :
```python
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## 📱 Test sur différents appareils

### Desktop (1920x1080)
- Navigation complète
- 3-4 colonnes de cards
- Tous les filtres visibles

### Tablette (768x1024)
- Menu déroulant
- 2 colonnes de cards
- Layout adapté

### Mobile (375x667)
- Menu hamburger
- 1 colonne
- Boutons full-width

---

## ✅ Checklist de validation

Avant de valider le projet, vérifier :

- [ ] Le serveur démarre sans erreur
- [ ] L'admin est accessible avec admin/admin123
- [ ] Un patient peut s'inscrire et se connecter
- [ ] Un médecin peut s'inscrire et se connecter
- [ ] Un patient peut prendre un RDV
- [ ] Un médecin peut confirmer un RDV
- [ ] Un médecin peut ajouter une ordonnance PDF
- [ ] Un patient peut voir son historique
- [ ] Les filtres Admin fonctionnent
- [ ] Les actions Admin fonctionnent
- [ ] L'API est accessible sur /api/
- [ ] Les permissions sont respectées
- [ ] Les validations fonctionnent (date passée, etc.)
- [ ] Le design est responsive
- [ ] Les messages flash s'affichent

---

## 🎉 Projet prêt !

Le projet est complet et fonctionnel. Vous pouvez maintenant :

1. **Tester** toutes les fonctionnalités
2. **Démontrer** le projet
3. **Développer** de nouvelles fonctionnalités si besoin
4. **Déployer** en production (voir documentation Django)

**Bon test ! 🚀**
