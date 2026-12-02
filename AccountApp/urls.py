from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/patient/', views.register_patient, name='register_patient'),
    path('register/doctor/', views.register_doctor, name='register_doctor'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('doctors/', views.doctors_list, name='doctors_list'),
    path('doctors/<int:pk>/', views.doctor_detail, name='doctor_detail'),
    path('patient/dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('doctor/dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
]
