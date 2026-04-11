from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('kyc-upload/', views.kyc_upload, name='kyc_upload'),
    path('logout/', views.logout, name='logout'),
]