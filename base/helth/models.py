from django.db import models
from auth.models import Citizen

class HealthInsuranceProvider(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'active', 'Active'
        INACTIVE = 'inactive', 'Inactive'

    name = models.CharField(max_length=255, verbose_name="Provider name (English)")
    name_arabic = models.CharField(max_length=255, verbose_name="Provider name (Arabic)")
    contact_number = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE
    )
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Health Insurance Provider"
        verbose_name_plural = "Health Insurance Providers"


class CoverageType(models.TextChoices):
    BASIC = 'basic', 'Basic Coverage'
    STANDARD = 'standard', 'Standard Coverage'
    PREMIUM = 'premium', 'Premium Coverage'


class HealthInsuranceStatus(models.TextChoices):
    ACTIVE = 'active', 'Active'
    EXPIRED = 'expired', 'Expired'
    PENDING = 'pending', 'Pending'
    SUSPENDED = 'suspended', 'Suspended'
    CANCELLED = 'cancelled', 'Cancelled'


class HealthInsurance(models.Model):
    citizen = models.ForeignKey(Citizen, on_delete=models.CASCADE, related_name='health_insurances')
    provider = models.ForeignKey(HealthInsuranceProvider, on_delete=models.CASCADE, related_name='policies')
    policy_number = models.CharField(max_length=100, unique=True)
    policy_number_arabic = models.CharField(max_length=100, blank=True)
    coverage_type = models.CharField(
        max_length=20,
        choices=CoverageType.choices,
        default=CoverageType.STANDARD
    )
    status = models.CharField(
        max_length=20,
        choices=HealthInsuranceStatus.choices,
        default=HealthInsuranceStatus.PENDING
    )
    enrollment_date = models.DateField()
    expiry_date = models.DateField()
    premium_amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.citizen.get_full_name()} - {self.policy_number}"

    class Meta:
        verbose_name = "Health Insurance"
        verbose_name_plural = "Health Insurances"
        ordering = ['-enrollment_date']