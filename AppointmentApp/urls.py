from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.book_appointment, name='book_appointment'),
    path('my-appointments/', views.my_appointments, name='my_appointments'),
    path('cancel/<int:pk>/', views.cancel_appointment, name='cancel_appointment'),
    path('doctor/appointments/', views.doctor_appointments, name='doctor_appointments'),
    path('update/<int:pk>/', views.update_appointment, name='update_appointment'),
    path('confirm/<int:pk>/', views.confirm_appointment, name='confirm_appointment'),
]
