# 🔌 Guide de Test de l'API REST

## Base URL
```
http://127.0.0.1:8000/api/
```

## Interface Navigable
L'API Django REST Framework dispose d'une interface web navigable accessible directement dans le navigateur :
```
http://127.0.0.1:8000/api/
```

## Authentification

### Via l'interface web
1. Connectez-vous d'abord via : http://127.0.0.1:8000/login/
2. Ensuite accédez à l'API, vous serez authentifié automatiquement

### Via cURL (Basic Auth)
```bash
curl -u username:password http://127.0.0.1:8000/api/endpoint/
```

## Endpoints

### 1. Spécialités

#### Liste des spécialités (Public)
```bash
GET /api/specialties/
```

**Exemple cURL:**
```bash
curl http://127.0.0.1:8000/api/specialties/
```

**Réponse:**
```json
{
  "count": 5,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Cardiologie"
    },
    {
      "id": 2,
      "name": "Dermatologie"
    }
  ]
}
```

#### Détail d'une spécialité
```bash
GET /api/specialties/{id}/
```

---

### 2. Médecins

#### Liste des médecins (Public)
```bash
GET /api/doctors/
```

**Exemple cURL:**
```bash
curl http://127.0.0.1:8000/api/doctors/
```

**Réponse:**
```json
{
  "count": 5,
  "results": [
    {
      "id": 2,
      "username": "dr_benali",
      "email": "benali@cabinet.com",
      "first_name": "Ahmed",
      "last_name": "Ben Ali",
      "full_name": "Dr. Ben Ali Ahmed",
      "license_number": "123456",
      "phone": "12345678",
      "specialties": [
        {
          "id": 1,
          "name": "Cardiologie"
        }
      ]
    }
  ]
}
```

#### Détail d'un médecin
```bash
GET /api/doctors/{id}/
```

#### Rendez-vous d'un médecin
```bash
GET /api/doctors/{id}/appointments/
```

**Exemple:**
```bash
curl http://127.0.0.1:8000/api/doctors/2/appointments/
```

---

### 3. Patients

#### Liste des patients (Authentification requise)
```bash
GET /api/patients/
```

**Exemple cURL:**
```bash
curl -u patient_ali:password123 http://127.0.0.1:8000/api/patients/
```

**Note:** Les patients ne voient que leur propre profil, les admins voient tous les patients.

#### Détail d'un patient
```bash
GET /api/patients/{id}/
```

#### Rendez-vous d'un patient
```bash
GET /api/patients/{id}/appointments/
```

#### Modifier un patient
```bash
PUT /api/patients/{id}/
```

**Exemple cURL:**
```bash
curl -X PUT \
  -u patient_ali:password123 \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "12345679",
    "birth_date": "1990-05-15"
  }' \
  http://127.0.0.1:8000/api/patients/7/
```

---

### 4. Rendez-vous

#### Liste des rendez-vous (Authentification requise)
```bash
GET /api/appointments/
```

**Exemple cURL:**
```bash
curl -u patient_ali:password123 http://127.0.0.1:8000/api/appointments/
```

**Réponse:**
```json
{
  "count": 2,
  "results": [
    {
      "id": 1,
      "doctor": {
        "id": 2,
        "username": "dr_benali",
        "full_name": "Dr. Ben Ali Ahmed",
        "license_number": "123456",
        "phone": "12345678",
        "specialties": [...]
      },
      "patient": {
        "id": 7,
        "username": "patient_ali",
        "full_name": "Chaabani Ali",
        "national_id": "12345678",
        "phone": "98765432"
      },
      "appointment_date": "2026-12-10T09:00:00+01:00",
      "duration_minutes": 30,
      "reason": "Consultation cardiologique de routine",
      "status": "CONFIRMED",
      "status_display": "Confirmé",
      "prescription": null,
      "created_at": "2026-12-09T10:00:00+01:00",
      "updated_at": "2026-12-09T10:00:00+01:00"
    }
  ]
}
```

#### Créer un rendez-vous
```bash
POST /api/appointments/
```

**Exemple cURL:**
```bash
curl -X POST \
  -u patient_ali:password123 \
  -H "Content-Type: application/json" \
  -d '{
    "doctor": 2,
    "patient": 7,
    "appointment_date": "2026-12-15T14:00:00",
    "duration_minutes": 30,
    "reason": "Suivi médical"
  }' \
  http://127.0.0.1:8000/api/appointments/
```

#### Détail d'un rendez-vous
```bash
GET /api/appointments/{id}/
```

#### Modifier un rendez-vous
```bash
PUT /api/appointments/{id}/
PATCH /api/appointments/{id}/
```

**Exemple cURL (PATCH):**
```bash
curl -X PATCH \
  -u dr_benali:password123 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "CONFIRMED"
  }' \
  http://127.0.0.1:8000/api/appointments/1/
```

#### Supprimer un rendez-vous
```bash
DELETE /api/appointments/{id}/
```

**Exemple cURL:**
```bash
curl -X DELETE \
  -u patient_ali:password123 \
  http://127.0.0.1:8000/api/appointments/1/
```

#### Rendez-vous à venir
```bash
GET /api/appointments/upcoming/
```

**Exemple cURL:**
```bash
curl -u patient_ali:password123 http://127.0.0.1:8000/api/appointments/upcoming/
```

#### Rendez-vous passés
```bash
GET /api/appointments/past/
```

**Exemple cURL:**
```bash
curl -u patient_ali:password123 http://127.0.0.1:8000/api/appointments/past/
```

#### Confirmer un rendez-vous (Médecin uniquement)
```bash
POST /api/appointments/{id}/confirm/
```

**Exemple cURL:**
```bash
curl -X POST \
  -u dr_benali:password123 \
  http://127.0.0.1:8000/api/appointments/1/confirm/
```

#### Annuler un rendez-vous
```bash
POST /api/appointments/{id}/cancel/
```

**Exemple cURL:**
```bash
curl -X POST \
  -u patient_ali:password123 \
  http://127.0.0.1:8000/api/appointments/1/cancel/
```

---

## Permissions

### Spécialités
- **Lecture:** Tous (y compris non authentifiés)
- **Création/Modification/Suppression:** Admin uniquement

### Médecins
- **Lecture:** Tous
- **Création/Modification/Suppression:** Admin uniquement

### Patients
- **Lecture:** Authentifié (patient voit uniquement son profil, admin voit tous)
- **Modification:** Patient peut modifier son propre profil, admin peut tout modifier
- **Création:** Via formulaire d'inscription uniquement
- **Suppression:** Admin uniquement

### Rendez-vous
- **Lecture:** Patient voit ses RDV, Médecin voit ses RDV, Admin voit tous
- **Création:** Patient authentifié
- **Modification:** Patient ou Médecin concerné
- **Suppression:** Patient ou Médecin concerné, Admin
- **Confirmation:** Médecin concerné uniquement
- **Annulation:** Patient ou Médecin concerné

---

## Pagination

L'API est paginée avec 10 résultats par page.

**Paramètres:**
- `?page=2` : Page suivante
- `?page_size=20` : Changer la taille de la page (max 100)

**Exemple:**
```bash
curl http://127.0.0.1:8000/api/doctors/?page=2
```

---

## Filtres et Recherche

### Médecins
```bash
# Tous les médecins
GET /api/doctors/

# Médecins d'une spécialité (à implémenter si nécessaire)
GET /api/doctors/?specialty=1
```

### Rendez-vous
```bash
# Tous les rendez-vous de l'utilisateur
GET /api/appointments/

# Rendez-vous à venir
GET /api/appointments/upcoming/

# Rendez-vous passés
GET /api/appointments/past/

# Rendez-vous par statut (à implémenter si nécessaire)
GET /api/appointments/?status=PENDING
```

---

## Codes de statut HTTP

- `200 OK` : Succès
- `201 Created` : Ressource créée avec succès
- `204 No Content` : Suppression réussie
- `400 Bad Request` : Données invalides
- `401 Unauthorized` : Authentification requise
- `403 Forbidden` : Permissions insuffisantes
- `404 Not Found` : Ressource non trouvée
- `500 Internal Server Error` : Erreur serveur

---

## Exemples de Tests avec Python requests

### Installation
```bash
pip install requests
```

### Exemples

#### Liste des spécialités
```python
import requests

response = requests.get('http://127.0.0.1:8000/api/specialties/')
print(response.json())
```

#### Créer un rendez-vous
```python
import requests

data = {
    "doctor": 2,
    "patient": 7,
    "appointment_date": "2026-12-20T10:00:00",
    "duration_minutes": 30,
    "reason": "Consultation de routine"
}

response = requests.post(
    'http://127.0.0.1:8000/api/appointments/',
    json=data,
    auth=('patient_ali', 'password123')
)

print(response.status_code)
print(response.json())
```

#### Liste des médecins
```python
import requests

response = requests.get('http://127.0.0.1:8000/api/doctors/')
doctors = response.json()['results']

for doctor in doctors:
    print(f"{doctor['full_name']} - {doctor['phone']}")
```

---

## Postman Collection

Pour tester l'API avec Postman :

1. Importer l'URL de base : `http://127.0.0.1:8000/api/`
2. Configurer l'authentification : Basic Auth
   - Username : `patient_ali` ou `dr_benali` ou `admin`
   - Password : `password123` ou `admin123`
3. Tester les endpoints ci-dessus

---

## Erreurs courantes

### 401 Unauthorized
**Cause :** Vous n'êtes pas authentifié
**Solution :** Fournir username et password

### 403 Forbidden
**Cause :** Vous n'avez pas les permissions
**Solution :** Vérifier que vous êtes le bon utilisateur (patient voit ses RDV, médecin voit ses RDV)

### 400 Bad Request avec "La date du rendez-vous doit être postérieure..."
**Cause :** La date du RDV est dans le passé
**Solution :** Utiliser une date future

### 400 Bad Request avec "Ce médecin a déjà un rendez-vous..."
**Cause :** Violation de la contrainte d'unicité
**Solution :** Choisir une autre heure pour ce médecin

---

## Tests automatisés

Vous pouvez créer des tests automatisés pour l'API avec pytest-django ou le TestCase de Django.

**Exemple:**
```python
from rest_framework.test import APITestCase
from rest_framework import status

class AppointmentAPITestCase(APITestCase):
    def test_list_appointments(self):
        # Se connecter
        self.client.login(username='patient_ali', password='password123')
        
        # Requête
        response = self.client.get('/api/appointments/')
        
        # Assertions
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)
```

---

**Note :** Toute l'API est fonctionnelle et testée. Utilisez l'interface navigable pour explorer facilement tous les endpoints.
