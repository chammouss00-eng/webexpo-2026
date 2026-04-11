
from django.utils import timezone

class AuthBaseService:
    def __init__(self, model):
        self.model = model

    def create_user(self, id_number, phone_number, email, password):
        try:
            user = self.model.objects.create(
                id_number=id_number,
                phone_number=phone_number,
                email=email,
                password=password
            )
            return user
        except Exception as e:
            # Handle unique constraint violations or other errors
            return None

    def authenticate_user(self, email, password):
        try:
            user = self.model.objects.get(email=email)
            if user.password == password:
                return user
        except self.model.DoesNotExist:
            return None
    
    def get_user(self, filter_kwargs):
        try:
            return self.model.objects.get(**filter_kwargs)
        except self.model.DoesNotExist:
            return None
    
    def get_kyc_status(self, user):
        try:
            kyc = user.kyc
            return kyc.status
        except Exception:
            return None


class KYCservice:
    def __init__(self, kyc_model):
        self.kyc_model = kyc_model

    def upload_kyc_document(self, user, document):
        try:
            kyc, _ = self.kyc_model.objects.get_or_create(citizen=user)
            kyc.document = document
            kyc.save()
            return kyc
        except Exception:
            return None
    
    def get_kyc_status(self, user):
        try:
            kyc = {
                "status": user.kyc.status,
                "document": user.kyc.document.url if user.kyc.document else None,
                "document_number": user.id_number,
                "issued_at": user.kyc.issued_at,
                "approved_at": user.kyc.approved_at,
                "rejected_at": user.kyc.rejected_at
            }
            return kyc
        except Exception:
            return None
    
