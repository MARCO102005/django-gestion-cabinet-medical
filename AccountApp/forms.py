from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Doctor, Patient, Specialty


class PatientRegistrationForm(UserCreationForm):
    """Formulaire d'inscription pour les patients"""
    
    first_name = forms.CharField(
        max_length=150,
        required=True,
        label='Prénom',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre prénom'})
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        label='Nom',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom'})
    )
    email = forms.EmailField(
        required=True,
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'votre.email@example.com'})
    )
    national_id = forms.CharField(
        max_length=8,
        required=True,
        label='Numéro CIN',
        help_text='Exactement 8 chiffres',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '12345678', 'pattern': '[0-9]{8}'})
    )
    phone = forms.CharField(
        max_length=8,
        required=True,
        label='Téléphone',
        help_text='Exactement 8 chiffres',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '12345678', 'pattern': '[0-9]{8}'})
    )
    birth_date = forms.DateField(
        required=True,
        label='Date de naissance',
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    
    class Meta:
        model = Patient
        fields = ('username', 'first_name', 'last_name', 'email', 'national_id', 'phone', 'birth_date', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Nom d\'utilisateur'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Mot de passe'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirmer le mot de passe'})


class DoctorRegistrationForm(UserCreationForm):
    """Formulaire d'inscription pour les médecins"""
    
    first_name = forms.CharField(
        max_length=150,
        required=True,
        label='Prénom',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre prénom'})
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        label='Nom',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom'})
    )
    email = forms.EmailField(
        required=True,
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'votre.email@example.com'})
    )
    license_number = forms.CharField(
        max_length=6,
        required=True,
        label='Numéro d\'inscription à l\'ordre',
        help_text='Exactement 6 caractères',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '123456', 'minlength': '6', 'maxlength': '6'})
    )
    phone = forms.CharField(
        max_length=8,
        required=True,
        label='Téléphone',
        help_text='Exactement 8 chiffres',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '12345678', 'pattern': '[0-9]{8}'})
    )
    specialties = forms.ModelMultipleChoiceField(
        queryset=Specialty.objects.all(),
        required=True,
        label='Spécialités',
        widget=forms.CheckboxSelectMultiple()
    )
    
    class Meta:
        model = Doctor
        fields = ('username', 'first_name', 'last_name', 'email', 'license_number', 'phone', 'specialties', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Nom d\'utilisateur'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Mot de passe'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirmer le mot de passe'})


class LoginForm(forms.Form):
    """Formulaire de connexion"""
    
    username = forms.CharField(
        max_length=150,
        required=True,
        label='Nom d\'utilisateur',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom d\'utilisateur'})
    )
    password = forms.CharField(
        required=True,
        label='Mot de passe',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Mot de passe'})
    )
