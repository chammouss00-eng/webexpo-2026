from django.urls import path
from . import views

urlpatterns = [
    path('request/', views.request_document, name='request_document'),
    path('my-documents/', views.my_documents, name='my_documents'),
    path('document/<int:document_id>/', views.document_detail, name='document_detail'),
]