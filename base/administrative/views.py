from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import AdministrativeDocument
from .services import ResidenceCertificate, FamilyCertificate, LostDocumentsDeclaration, InsuranceID
from auth.models import Citizen

def request_document(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    user = get_object_or_404(Citizen, id=user_id)
    
    if request.method == 'POST':
        document_type = request.POST.get('document_type')
        
        # For MVP, skip DB check and just generate dummy data
        service = None
        if document_type == AdministrativeDocument.DocumentType.RESIDENCE_CERTIFICATE:
            service = ResidenceCertificate()
        elif document_type == AdministrativeDocument.DocumentType.FAMILY_CERTIFICATE:
            service = FamilyCertificate()
        elif document_type == AdministrativeDocument.DocumentType.LOST_DOCUMENTS_DECLARATION:
            service = LostDocumentsDeclaration()
        elif document_type == AdministrativeDocument.DocumentType.INSURANCE_ID:
            service = InsuranceID()
        
        if service:
            if document_type == AdministrativeDocument.DocumentType.RESIDENCE_CERTIFICATE:
                document = service.residence_certificate(user)
            elif document_type == AdministrativeDocument.DocumentType.FAMILY_CERTIFICATE:
                document = service.family_certificate(user)
            elif document_type == AdministrativeDocument.DocumentType.LOST_DOCUMENTS_DECLARATION:
                document = service.lost_documents_declaration(user)
            elif document_type == AdministrativeDocument.DocumentType.INSURANCE_ID:
                document = service.insurance_id(user)
            messages.success(request, f'{document_type} requested successfully!')
            return redirect('my_documents')
        else:
            messages.error(request, 'Invalid document type.')
    
    context = {
        'document_types': AdministrativeDocument.DocumentType.choices,
    }
    return render(request, 'administrative/request_document.html', context)

def my_documents(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    # For MVP, return dummy documents instead of querying DB
    user = get_object_or_404(Citizen, id=user_id)
    dummy_documents = [
        {
            'id': 'dummy-1',
            'user': user,
            'document_type': AdministrativeDocument.DocumentType.RESIDENCE_CERTIFICATE,
            'document_type_display': 'شهادة إقامة',
            'extra_metadata': {},
            'issued_date': timezone.now().date(),
            'expiration_date': timezone.now().date() + timedelta(days=365),
            'status': 'active',
            'status_display': 'نشط'
        },
        {
            'id': 'dummy-2',
            'user': user,
            'document_type': AdministrativeDocument.DocumentType.FAMILY_CERTIFICATE,
            'document_type_display': 'شهادة عائلية',
            'extra_metadata': {},
            'issued_date': timezone.now().date(),
            'expiration_date': timezone.now().date() + timedelta(days=365),
            'status': 'active',
            'status_display': 'نشط'
        }
    ]
    context = {
        'documents': dummy_documents,
    }
    return render(request, 'administrative/my_documents.html', context)

def document_detail(request, document_id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    user = get_object_or_404(Citizen, id=user_id)
    
    # For MVP, use dummy documents
    dummy_documents = {
        'dummy-1': {
            'id': 'dummy-1',
            'user': user,
            'document_type': AdministrativeDocument.DocumentType.RESIDENCE_CERTIFICATE,
            'document_type_display': 'شهادة إقامة',
            'extra_metadata': {},
            'issued_date': timezone.now().date(),
            'expiration_date': timezone.now().date() + timedelta(days=365),
            'status': 'active',
            'status_display': 'نشط'
        },
        'dummy-2': {
            'id': 'dummy-2',
            'user': user,
            'document_type': AdministrativeDocument.DocumentType.FAMILY_CERTIFICATE,
            'document_type_display': 'شهادة عائلية',
            'extra_metadata': {},
            'issued_date': timezone.now().date(),
            'expiration_date': timezone.now().date() + timedelta(days=365),
            'status': 'active',
            'status_display': 'نشط'
        }
    }
    
    document = dummy_documents.get(document_id)
    if not document:
        # Handle not found
        messages.error(request, 'Document not found.')
        return redirect('my_documents')
    
    service = DocumentsBase()
    status = service.track_document_status(document)
    is_valid = service.verify_document(document)
    
    context = {
        'document': document,
        'status': status,
        'is_valid': is_valid,
    }
    return render(request, 'administrative/document_detail.html', context)
