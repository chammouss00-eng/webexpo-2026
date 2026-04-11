from django.utils import timezone
from datetime import timedelta
import uuid
from .models import AdministrativeDocument

class DocumentsBase:
    def __init__(self):
        pass
    
    def generate_document(self, user, document_type, extra_metadata=None):
        # Calculate expiration date based on document type
        expiration_date = self._calculate_expiration_date(document_type)
        issued_date = timezone.now().date()
        
        # Return dummy data instead of creating DB record
        return {
            'id': str(uuid.uuid4()),  # Dummy UUID
            'user': user,
            'document_type': document_type,
            'extra_metadata': extra_metadata or {},
            'issued_date': issued_date,
            'expiration_date': expiration_date,
            'status': 'active'  # Dummy status
        }
    
    def verify_document(self, document):
        # Check if document exists and is not expired
        if not document:
            return False
        today = timezone.now().date()
        return document['expiration_date'] >= today
    
    def track_document_status(self, document):
        if not document:
            return "not_found"
        today = timezone.now().date()
        if document['expiration_date'] < today:
            return "expired"
        elif document['issued_date'] <= today <= document['expiration_date']:
            return "active"
        else:
            return "pending"
    
    def _calculate_expiration_date(self, document_type):
        # Default expiration logic - can be overridden
        base_date = timezone.now().date()
        if document_type == AdministrativeDocument.DocumentType.RESIDENCE_CERTIFICATE:
            return base_date + timedelta(days=365)
        elif document_type == AdministrativeDocument.DocumentType.FAMILY_CERTIFICATE:
            return base_date + timedelta(days=365)
        elif document_type == AdministrativeDocument.DocumentType.LOST_DOCUMENTS_DECLARATION:
            return base_date + timedelta(days=30)
        elif document_type == AdministrativeDocument.DocumentType.INSURANCE_ID:
            return base_date + timedelta(days=365)
        else:
            return base_date + timedelta(days=365)  # Default 1 year



class ResidenceCertificate(DocumentsBase):
    def residence_certificate(self, user, extra_metadata=None):
        return self.generate_document(user, AdministrativeDocument.DocumentType.RESIDENCE_CERTIFICATE, extra_metadata)

class FamilyCertificate(DocumentsBase):
    def family_certificate(self, user, extra_metadata=None):
        return self.generate_document(user, AdministrativeDocument.DocumentType.FAMILY_CERTIFICATE, extra_metadata)


class LostDocumentsDeclaration(DocumentsBase):
    def lost_documents_declaration(self, user, extra_metadata=None):
        return self.generate_document(user, AdministrativeDocument.DocumentType.LOST_DOCUMENTS_DECLARATION, extra_metadata)

class InsuranceID(DocumentsBase):
    def insurance_id(self, user, extra_metadata=None):
        return self.generate_document(user, AdministrativeDocument.DocumentType.INSURANCE_ID, extra_metadata)

