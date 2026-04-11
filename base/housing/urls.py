from django.urls import path
from . import views

app_name = 'housing'

urlpatterns = [
    path('applications/', views.application_list, name='application_list'),
]
