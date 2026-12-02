from rest_framework import serializers
from .models import User, Doctor, Patient, Specialty


class SpecialtySerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Specialty"""
    
    class Meta:
        model = Specialty
        fields = ['id', 'name']


class DoctorSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Doctor"""
    
    specialties = SpecialtySerializer(many=True, read_only=True)
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Doctor
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'full_name', 
                  'license_number', 'phone', 'specialties']
        read_only_fields = ['username', 'email']
    
    def get_full_name(self, obj):
        return f"Dr. {obj.last_name} {obj.first_name}"


class PatientSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Patient"""
    
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Patient
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'full_name',
                  'national_id', 'phone', 'birth_date']
        read_only_fields = ['username', 'email']
    
    def get_full_name(self, obj):
        return f"{obj.last_name} {obj.first_name}"
