# Script PowerShell - Push automatique vers GitHub
# Usage: .\git-push.ps1

Write-Host "🚀 Push du projet Django vers GitHub" -ForegroundColor Cyan
Write-Host ""

# Demander le nom d'utilisateur GitHub
$username = Read-Host "Entrez votre nom d'utilisateur GitHub"

if ([string]::IsNullOrWhiteSpace($username)) {
    Write-Host "❌ Erreur : Nom d'utilisateur requis" -ForegroundColor Red
    exit 1
}

# Vérifier si Git est installé
$gitVersion = git --version 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Erreur : Git n'est pas installé" -ForegroundColor Red
    Write-Host "Téléchargez Git depuis : https://git-scm.com/download/win" -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ Git détecté : $gitVersion" -ForegroundColor Green
Write-Host ""

# Vérifier si le dossier .git existe déjà
if (Test-Path ".git") {
    Write-Host "⚠️  Repository Git déjà initialisé" -ForegroundColor Yellow
    $reinit = Read-Host "Voulez-vous réinitialiser ? (oui/non)"
    if ($reinit -eq "oui") {
        Remove-Item -Recurse -Force ".git"
        Write-Host "✅ Repository Git supprimé" -ForegroundColor Green
    }
}

# Initialiser Git si nécessaire
if (-not (Test-Path ".git")) {
    Write-Host "📦 Initialisation du repository Git..." -ForegroundColor Cyan
    git init
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Repository Git initialisé" -ForegroundColor Green
    } else {
        Write-Host "❌ Erreur lors de l'initialisation" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""

# Vérifier la configuration Git
$gitName = git config user.name
$gitEmail = git config user.email

if ([string]::IsNullOrWhiteSpace($gitName) -or [string]::IsNullOrWhiteSpace($gitEmail)) {
    Write-Host "⚙️  Configuration de votre identité Git..." -ForegroundColor Cyan
    $name = Read-Host "Entrez votre nom (ex: John Doe)"
    $email = Read-Host "Entrez votre email (ex: john@example.com)"
    
    git config --global user.name "$name"
    git config --global user.email "$email"
    
    Write-Host "✅ Identité Git configurée" -ForegroundColor Green
} else {
    Write-Host "✅ Identité Git : $gitName <$gitEmail>" -ForegroundColor Green
}

Write-Host ""

# Ajouter tous les fichiers
Write-Host "📝 Ajout des fichiers au staging..." -ForegroundColor Cyan
git add .

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Fichiers ajoutés" -ForegroundColor Green
} else {
    Write-Host "❌ Erreur lors de l'ajout des fichiers" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Créer le commit
Write-Host "💾 Création du commit..." -ForegroundColor Cyan
git commit -m "🎉 Initial commit - Projet Gestion Cabinet Médical Django (Chapitre 3 conforme)"

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Commit créé" -ForegroundColor Green
} else {
    Write-Host "⚠️  Aucun changement à commiter ou erreur" -ForegroundColor Yellow
}

Write-Host ""

# Renommer la branche en main
Write-Host "🌿 Renommage de la branche en 'main'..." -ForegroundColor Cyan
git branch -M main
Write-Host "✅ Branche renommée en 'main'" -ForegroundColor Green

Write-Host ""

# Vérifier si le remote existe déjà
$remoteUrl = git remote get-url origin 2>$null

if ($LASTEXITCODE -eq 0) {
    Write-Host "⚠️  Remote 'origin' déjà configuré : $remoteUrl" -ForegroundColor Yellow
    $changeRemote = Read-Host "Voulez-vous le changer ? (oui/non)"
    if ($changeRemote -eq "oui") {
        git remote remove origin
        Write-Host "✅ Remote 'origin' supprimé" -ForegroundColor Green
        $remoteUrl = $null
    }
}

# Ajouter le remote si nécessaire
if ([string]::IsNullOrWhiteSpace($remoteUrl)) {
    Write-Host "🔗 Ajout du remote 'origin'..." -ForegroundColor Cyan
    $repoUrl = "https://github.com/$username/django-gestion-cabinet-medical.git"
    git remote add origin $repoUrl
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Remote ajouté : $repoUrl" -ForegroundColor Green
    } else {
        Write-Host "❌ Erreur lors de l'ajout du remote" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Yellow
Write-Host "ÉTAPE FINALE : Push vers GitHub" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Yellow
Write-Host ""
Write-Host "⚠️  IMPORTANT : Authentification GitHub requise" -ForegroundColor Yellow
Write-Host ""
Write-Host "Lors du push, GitHub vous demandera :" -ForegroundColor Cyan
Write-Host "  - Username : $username" -ForegroundColor White
Write-Host "  - Password : Votre PERSONAL ACCESS TOKEN (PAS votre mot de passe)" -ForegroundColor White
Write-Host ""
Write-Host "Si vous n'avez pas de token, créez-en un :" -ForegroundColor Cyan
Write-Host "  1. https://github.com/settings/tokens" -ForegroundColor White
Write-Host "  2. Generate new token (classic)" -ForegroundColor White
Write-Host "  3. Cocher 'repo' (accès complet)" -ForegroundColor White
Write-Host "  4. Generate token" -ForegroundColor White
Write-Host "  5. Copier le token (il ne sera affiché qu'une fois !)" -ForegroundColor White
Write-Host ""

$continue = Read-Host "Voulez-vous continuer avec le push ? (oui/non)"

if ($continue -ne "oui") {
    Write-Host "❌ Push annulé" -ForegroundColor Red
    Write-Host ""
    Write-Host "Pour pousser manuellement plus tard :" -ForegroundColor Cyan
    Write-Host "  git push -u origin main" -ForegroundColor White
    exit 0
}

Write-Host ""
Write-Host "🚀 Push en cours vers GitHub..." -ForegroundColor Cyan
Write-Host ""

git push -u origin main

Write-Host ""

if ($LASTEXITCODE -eq 0) {
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "✅ SUCCÈS ! Projet publié sur GitHub" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "🔗 Lien du repository :" -ForegroundColor Cyan
    Write-Host "   https://github.com/$username/django-gestion-cabinet-medical" -ForegroundColor White
    Write-Host ""
    Write-Host "📋 Pour cloner votre projet :" -ForegroundColor Cyan
    Write-Host "   git clone https://github.com/$username/django-gestion-cabinet-medical.git" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "❌ ERREUR lors du push" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Causes possibles :" -ForegroundColor Yellow
    Write-Host "  1. Repository GitHub n'existe pas encore" -ForegroundColor White
    Write-Host "     → Créez-le sur : https://github.com/new" -ForegroundColor Cyan
    Write-Host "     → Nom : django-gestion-cabinet-medical" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "  2. Problème d'authentification" -ForegroundColor White
    Write-Host "     → Vérifiez votre Personal Access Token" -ForegroundColor Cyan
    Write-Host "     → https://github.com/settings/tokens" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "  3. Permissions insuffisantes" -ForegroundColor White
    Write-Host "     → Le token doit avoir le scope 'repo'" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Réessayez avec : .\git-push.ps1" -ForegroundColor Cyan
    Write-Host ""
    exit 1
}
