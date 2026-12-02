# 🚀 Guide Complet - Publier le Projet sur GitHub

## 📋 Pré-requis

- ✅ Compte GitHub : https://github.com/
- ✅ Git installé sur votre machine
- ✅ Projet Django prêt : `c:\Users\MSI\Downloads\Prosit-9 (1)\django`

---

## 🎯 Méthode 1 : Via Interface GitHub (Plus Simple)

### Étape 1 : Créer le Repository sur GitHub (2 min)

1. **Ouvrir GitHub** : https://github.com/
2. **Se connecter** avec vos identifiants
3. **Cliquer** sur le bouton **"+"** en haut à droite
4. **Sélectionner** : **"New repository"**
5. **Remplir le formulaire** :
   
   ```
   Repository name: django-gestion-cabinet-medical
   Description: Projet Django - Gestion des Rendez-vous d'un Cabinet Médical (Chapitre 3)
   Visibility: ✅ Public (ou Private selon préférence)
   
   ❌ Ne PAS cocher "Add a README file"
   ❌ Ne PAS ajouter .gitignore
   ❌ Ne PAS choisir de licence (pour l'instant)
   ```

6. **Cliquer** : **"Create repository"** (bouton vert)
7. **Résultat** : Page avec instructions "Quick setup"

**🔗 Votre lien sera : `https://github.com/VOTRE_USERNAME/django-gestion-cabinet-medical`**

---

### Étape 2 : Préparer le Projet Local (3 min)

**Ouvrir PowerShell** et exécuter les commandes suivantes :

```powershell
# 1. Aller dans le dossier du projet
cd "c:\Users\MSI\Downloads\Prosit-9 (1)\django"

# 2. Vérifier que Git est installé
git --version
# Si erreur "git n'est pas reconnu" : installer Git depuis https://git-scm.com/download/win
```

---

### Étape 3 : Créer .gitignore (Important !)

**Créer le fichier `.gitignore`** pour exclure les fichiers sensibles :

```powershell
# Créer le fichier .gitignore
@"
# Python
*.pyc
*.pyo
*.pyd
__pycache__/
*.so
*.egg
*.egg-info/
dist/
build/

# Django
*.log
db.sqlite3
db.sqlite3-journal
/media
/staticfiles
local_settings.py

# Environnement virtuel
env/
venv/
ENV/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Secrets
*.env
.env.local
secrets.json

# Migrations (optionnel, décommentez si vous ne voulez pas versionner les migrations)
# */migrations/*.py
# !*/migrations/__init__.py
"@ | Out-File -FilePath ".gitignore" -Encoding UTF8
```

---

### Étape 4 : Initialiser Git et Pousser (3 min)

**Exécuter les commandes suivantes** (remplacer `VOTRE_USERNAME` par votre nom d'utilisateur GitHub) :

```powershell
# 1. Initialiser le dépôt Git local
git init

# 2. Configurer votre identité Git (si première fois)
git config --global user.name "Votre Nom"
git config --global user.email "votre.email@example.com"

# 3. Ajouter tous les fichiers (sauf ceux dans .gitignore)
git add .

# 4. Créer le premier commit
git commit -m "🎉 Initial commit - Projet Gestion Cabinet Médical Django (Chapitre 3 conforme)"

# 5. Renommer la branche principale en 'main'
git branch -M main

# 6. Lier au repository GitHub (REMPLACER VOTRE_USERNAME)
git remote add origin https://github.com/VOTRE_USERNAME/django-gestion-cabinet-medical.git

# 7. Pousser le code sur GitHub
git push -u origin main
```

**Lors du push, GitHub vous demandera de vous authentifier :**
- **Username** : votre nom d'utilisateur GitHub
- **Password** : votre **Personal Access Token** (PAS votre mot de passe GitHub classique)

---

### Étape 5 : Créer un Personal Access Token (si nécessaire)

Si vous n'avez pas encore de token :

1. **Aller sur GitHub** : https://github.com/settings/tokens
2. **Cliquer** : **"Generate new token"** > **"Generate new token (classic)"**
3. **Remplir** :
   - Note : `Django Project Push`
   - Expiration : `90 days` (ou autre)
   - Scopes : ✅ Cocher **"repo"** (accès complet aux repositories)
4. **Cliquer** : **"Generate token"** (bouton vert en bas)
5. **Copier le token** (il ne sera affiché qu'une fois !)
6. **Utiliser ce token comme "password"** lors du `git push`

---

### Étape 6 : Vérifier sur GitHub

1. **Ouvrir** : `https://github.com/VOTRE_USERNAME/django-gestion-cabinet-medical`
2. **Vérifier** :
   - ✅ Tous les fichiers sont présents
   - ✅ Le README.md s'affiche
   - ✅ Pas de dossier `env/` (exclu par .gitignore)
   - ✅ Pas de `db.sqlite3` (exclu par .gitignore)

---

## 🎯 Méthode 2 : Via GitHub Desktop (Interface Graphique)

### Si vous préférez une interface graphique :

1. **Télécharger GitHub Desktop** : https://desktop.github.com/
2. **Installer et se connecter** avec votre compte GitHub
3. **Cliquer** : **"File"** > **"Add local repository"**
4. **Sélectionner** : `c:\Users\MSI\Downloads\Prosit-9 (1)\django`
5. **Cliquer** : **"Create repository"** (si pas encore initialisé)
6. **Remplir** :
   - Name : `django-gestion-cabinet-medical`
   - Description : `Projet Django - Gestion Cabinet Médical`
7. **Créer le .gitignore** (voir Étape 3 ci-dessus)
8. **Commit** : Écrire "Initial commit" et cliquer **"Commit to main"**
9. **Publish** : Cliquer **"Publish repository"** (bouton en haut)
10. **Choisir** : Public ou Private
11. **Publier** : Cliquer **"Publish repository"**

---

## 📝 Créer un README.md GitHub (Recommandé)

Créer un **README.md** pour la page d'accueil du repository :

```powershell
# Créer README.md
@"
# 🏥 Projet Django - Gestion des Rendez-vous d'un Cabinet Médical

## 📋 Description

Application web de gestion des rendez-vous d'un cabinet médical développée avec **Django 5.2**, conforme au **Chapitre 3 (Dashboard Admin)** du cours Framework Django.

## ✨ Fonctionnalités

### Modèles
- **User** : Modèle utilisateur personnalisé (héritage AbstractUser)
- **Doctor** : Médecins avec spécialités, numéro d'inscription à l'ordre
- **Patient** : Patients avec CIN, date de naissance
- **Specialty** : Spécialités médicales (Cardiologie, Dermatologie, etc.)
- **Appointment** : Rendez-vous médicaux avec statut, ordonnance PDF

### Dashboard Admin Personnalisé
- ✅ Configuration complète avec \`@admin.register\` et \`ModelAdmin\`
- ✅ Recherche avancée avec \`search_fields\` (lookups sur FK)
- ✅ Filtres personnalisés : \`SimpleListFilter\` (Aujourd'hui, Cette semaine, À venir)
- ✅ Actions en masse : Confirmer/Annuler rendez-vous
- ✅ Inline : Historique des rendez-vous dans la fiche patient
- ✅ \`autocomplete_fields\` pour Doctor/Patient
- ✅ \`filter_horizontal\` pour les spécialités
- ✅ \`get_readonly_fields()\` : identifiants métier non modifiables après création
- ✅ Gestion des permissions : groupe "Secrétaires" avec accès limité

### Validation des Données
- ✅ Validators : MinLengthValidator, RegexValidator, FileExtensionValidator
- ✅ Contrainte d'unicité : Un médecin ne peut pas avoir 2 RDV à la même heure
- ✅ Méthode \`clean()\` : Date de rendez-vous doit être future

### API REST (Bonus)
- ✅ Django REST Framework
- ✅ Endpoints CRUD pour tous les modèles
- ✅ Permissions personnalisées

## 🚀 Installation

\`\`\`bash
# 1. Cloner le repository
git clone https://github.com/VOTRE_USERNAME/django-gestion-cabinet-medical.git
cd django-gestion-cabinet-medical

# 2. Créer l'environnement virtuel
python -m venv env

# 3. Activer l'environnement virtuel
# Windows PowerShell
.\env\Scripts\Activate.ps1
# Windows CMD
env\Scripts\activate.bat
# Linux/Mac
source env/bin/activate

# 4. Installer les dépendances
pip install -r requirements.txt

# 5. Appliquer les migrations
python manage.py migrate

# 6. Charger les données de test (optionnel)
python manage.py shell < populate_data.py

# 7. Créer un superutilisateur
python manage.py createsuperuser

# 8. Lancer le serveur
python manage.py runserver
\`\`\`

## 🌐 Accès

- **Dashboard Admin** : http://127.0.0.1:8000/admin/
- **API REST** : http://127.0.0.1:8000/api/
- **Front-Office** : http://127.0.0.1:8000/

### Comptes de Test

\`\`\`
Superuser : admin / admin123
Patient : patient_ali / password123
Médecin : dr_benali / password123
\`\`\`

## 📚 Technologies

- **Backend** : Django 5.2 (Python 3.12)
- **Base de données** : SQLite (dev) / PostgreSQL (prod)
- **API** : Django REST Framework 3.15
- **Frontend** : Bootstrap 5
- **Authentification** : Django Auth

## 📖 Documentation

- \`TEST_ADMIN.md\` : Guide de test complet (8 sections, 27 tests)
- \`CONFORMITE_CHAPITRE_3.md\` : Checklist de conformité
- \`QUICK_ACTIONS.md\` : Actions rapides pour finaliser
- \`API_TESTING.md\` : Tests API REST

## 🎯 Conformité

✅ **100% conforme** au Chapitre 3 du cours Framework Django  
✅ **Tous les critères obligatoires** du cahier des charges  
✅ **Toutes les fonctionnalités "Pour aller plus loin"**

## 📄 Licence

Ce projet est un travail académique dans le cadre du cours Framework Django (AU 2026-2027).

## 👤 Auteur

[Votre Nom] - [Votre Email]

---

**🎓 Projet développé dans le cadre du cours Framework Django - Chapitre 3 : Dashboard Admin**
"@ | Out-File -FilePath "README.md" -Encoding UTF8

# Ajouter, commiter et pousser le README
git add README.md
git commit -m "📝 Ajout README.md"
git push
```

---

## 🔧 Créer requirements.txt (Important !)

**Générer la liste des dépendances** :

```powershell
# Activer l'environnement virtuel
.\env\Scripts\python.exe -m pip freeze > requirements.txt

# Vérifier le contenu
cat requirements.txt

# Ajouter, commiter et pousser
git add requirements.txt
git commit -m "📦 Ajout requirements.txt"
git push
```

---

## 📊 Résultat Final

Votre repository GitHub contiendra :

```
django-gestion-cabinet-medical/
├── README.md                     ⭐ Page d'accueil GitHub
├── .gitignore                    🔒 Fichiers exclus
├── requirements.txt              📦 Dépendances Python
├── manage.py
├── AccountApp/
├── AppointmentApp/
├── GestionCabinetMedical/
├── templates/
├── TEST_ADMIN.md
├── CONFORMITE_CHAPITRE_3.md
├── QUICK_ACTIONS.md
├── API_TESTING.md
└── ...
```

**Fichiers EXCLUS (via .gitignore) :**
- ❌ `env/` (environnement virtuel)
- ❌ `db.sqlite3` (base de données locale)
- ❌ `__pycache__/` (fichiers compilés)
- ❌ `*.pyc`, `*.log`

---

## 🔗 Obtenir le Lien du Repository

Une fois publié, votre lien sera :

```
https://github.com/VOTRE_USERNAME/django-gestion-cabinet-medical
```

**Remplacer `VOTRE_USERNAME`** par votre nom d'utilisateur GitHub.

**Exemple :**
- Si votre username est `john-doe`
- Le lien sera : `https://github.com/john-doe/django-gestion-cabinet-medical`

---

## 🆘 Résolution des Problèmes

### Erreur : "git n'est pas reconnu"
**Solution** : Installer Git depuis https://git-scm.com/download/win

### Erreur : "Permission denied (publickey)"
**Solution** : Utiliser HTTPS au lieu de SSH, ou configurer une clé SSH

### Erreur : "Authentication failed"
**Solution** : Utiliser un Personal Access Token au lieu du mot de passe

### Le dossier env/ est poussé sur GitHub
**Solution** :
```powershell
# Supprimer env/ du repository (pas du disque)
git rm -r --cached env/
git commit -m "🗑️ Retrait du dossier env/"
git push
```

### db.sqlite3 est poussé sur GitHub
**Solution** :
```powershell
# Supprimer db.sqlite3 du repository
git rm --cached db.sqlite3
git commit -m "🗑️ Retrait de la base de données"
git push
```

---

## 📝 Commandes Git Utiles

```powershell
# Voir l'état des fichiers
git status

# Voir l'historique des commits
git log --oneline

# Ajouter des fichiers spécifiques
git add README.md CONFORMITE_CHAPITRE_3.md

# Annuler un fichier avant commit
git restore --staged fichier.txt

# Voir les fichiers ignorés
git status --ignored

# Pousser après modifications
git add .
git commit -m "✨ Ajout de nouvelles fonctionnalités"
git push
```

---

## ✅ Checklist Finale

Avant de partager le lien :

- [ ] Repository créé sur GitHub
- [ ] .gitignore créé et configuré
- [ ] Git initialisé localement
- [ ] Code poussé sur GitHub (`git push`)
- [ ] README.md créé et affiché sur GitHub
- [ ] requirements.txt généré et poussé
- [ ] Vérifier que `env/` et `db.sqlite3` ne sont PAS sur GitHub
- [ ] Tester le clone : `git clone https://github.com/VOTRE_USERNAME/django-gestion-cabinet-medical.git`

---

## 🎉 Succès !

Votre projet est maintenant public sur GitHub !

**Lien du repository** : `https://github.com/VOTRE_USERNAME/django-gestion-cabinet-medical`

**Partager ce lien** pour permettre à d'autres de cloner, installer et tester votre projet Django.

---

**📧 Besoin d'aide ? Consultez la documentation Git : https://git-scm.com/doc**
