from django.urls import path
from . import views

app_name = 'transport'

urlpatterns = [
    path('dues/', views.transport_dues, name='transport_dues'),
    path('register-vehicle/', views.register_vehicle, name='register_vehicle'),
    path('my-vehicles/', views.my_vehicles, name='my_vehicles'),
]