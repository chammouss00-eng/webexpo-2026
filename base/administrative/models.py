from django.db import models

# Create your models here.

class DocumentType(models.TextChoices):
    RESIDENCE_CERTIFICATE = "residence_certificate"
    FAMILY_CERTIFICATE = "family_certificate"
    LOST_DOCUMENTS_DECLARATION = "lost_documents_declaration"
    INSURANCE_ID = "insurance_id"

class AdministrativeDocument(models.Model):
    user = models.ForeignKey('custom_auth.Citizen', on_delete=models.CASCADE, related_name='administrative_documents')
    document_type = models.CharField(max_length=255, choices=DocumentType.choices)
    document_file = models.FileField(upload_to='administrative_documents/', null=True, blank=True)
    extra_metadata = models.JSONField(blank=True, null=True)

    issued_date = models.DateField()
    expiration_date = models.DateField()

    def __str__(self):
        return self.name