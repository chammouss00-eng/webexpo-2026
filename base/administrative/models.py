from django.db import models
from django.utils import timezone

class DocumentType(models.TextChoices):
    RESIDENCE_CERTIFICATE = "residence_certificate", "شهادة إقامة"
    FAMILY_CERTIFICATE = "family_certificate", "شهادة عائلية"
    LOST_DOCUMENTS_DECLARATION = "lost_documents_declaration", "تصريح بضياع وثائق"
    INSURANCE_ID = "insurance_id", "بطاقة التأمين"

class AdministrativeDocument(models.Model):
    class DocumentType(models.TextChoices):
        RESIDENCE_CERTIFICATE = "residence_certificate", "شهادة إقامة"
        FAMILY_CERTIFICATE = "family_certificate", "شهادة عائلية"
        LOST_DOCUMENTS_DECLARATION = "lost_documents_declaration", "تصريح بضياع وثائق"
        INSURANCE_ID = "insurance_id", "بطاقة التأمين"

    user = models.ForeignKey('custom_auth.Citizen', on_delete=models.CASCADE, related_name='administrative_documents')
    document_type = models.CharField(max_length=255, choices=DocumentType.choices)
    document_file = models.FileField(upload_to='administrative_documents/', null=True, blank=True)
    extra_metadata = models.JSONField(blank=True, null=True)
    issued_date = models.DateField(default=timezone.now)
    expiration_date = models.DateField()

    def __str__(self):
        return f"{self.get_document_type_display()} - {self.user}"