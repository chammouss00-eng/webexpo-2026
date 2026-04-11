from django.db import models

# Create your models here.

class KYCstatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    APPROVED = 'approved', 'Approved'
    REJECTED = 'rejected', 'Rejected'

class Citizen(models.Model):
    first_name = models.CharField(max_length=255, blank=True, null=True)
    last_name = models.CharField(max_length=255, blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    birth_city = models.CharField(max_length=255, blank=True, null=True)
    birth_province = models.CharField(max_length=255, blank=True, null=True)
    birth_act_number = models.CharField(max_length=100, blank=True, null=True)
    id_number = models.CharField(max_length=100, unique=True)

    phone_number = models.CharField(max_length=20)
    name = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=KYCstatus.choices, default=KYCstatus.PENDING)

    def __str__(self):
        if self.first_name and self.last_name:
            return f"{self.last_name} {self.first_name}"
        return self.name or self.email or f"Citizen {self.id}"



class Kyc(models.Model):
    citizen = models.OneToOneField(Citizen, on_delete=models.CASCADE, related_name='kyc')
    status = models.CharField(max_length=20, choices=KYCstatus.choices, default=KYCstatus.PENDING)
    document = models.FileField(upload_to='kyc_documents/', null=True, blank=True)

    def __str__(self):
        return f"KYC for {self.citizen.name} - {self.status}"


class Notification(models.Model):
    class Type(models.TextChoices):
        INFO = 'info', 'Info'
        SUCCESS = 'success', 'Success'
        WARNING = 'warning', 'Warning'
        ALERT = 'alert', 'Alert'

    citizen = models.ForeignKey(Citizen, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=255)
    body = models.TextField(blank=True)
    notif_type = models.CharField(max_length=20, choices=Type.choices, default=Type.INFO)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    url = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.notif_type}] {self.title} -> {self.citizen}"