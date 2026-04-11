from django.urls import path
from . import views

app_name = 'finance'

urlpatterns = [
    path('taxes/', views.tax_list, name='tax_list'),
    path('unpaid-taxes/', views.unpaid_taxes, name='unpaid_taxes'),
]