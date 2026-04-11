from django.urls import path
from . import views

urlpatterns = [
    path('status/', views.health_insurance_status, name='health_insurance_status'),
    path('active/', views.active_health_insurance, name='active_health_insurance'),
    path('all/', views.all_health_insurance, name='all_health_insurance'),
]
