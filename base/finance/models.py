from django.db import models
from auth.models import Citizen

class Tax(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'active', 'Active'
        INACTIVE = 'inactive', 'Inactive'

    class Jurisdiction(models.TextChoices):
        NATIONAL = 'national', 'National'
        LOCAL = 'local', 'Local'

    name = models.CharField(max_length=255, verbose_name="Tax name (English)")
    name_arabic = models.CharField(max_length=255, verbose_name="Tax name (Arabic)")
    rate = models.CharField(max_length=50, help_text="Tax rate (e.g., 19%, Variable)")
    jurisdiction = models.CharField(
        max_length=20,
        choices=Jurisdiction.choices,
        default=Jurisdiction.NATIONAL
    )
    effective_start_date = models.DateField()
    effective_end_date = models.DateField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE
    )
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.rate})"

    class Meta:
        verbose_name = "Tax"
        verbose_name_plural = "Taxes"

class TaxDueStatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    PAID = 'paid', 'Paid'
    OVERDUE = 'overdue', 'Overdue'
    CANCELLED = 'cancelled', 'Cancelled'

class TaxDue(models.Model):
    citizen = models.ForeignKey(Citizen, on_delete=models.CASCADE, related_name='tax_dues')
    tax = models.ForeignKey(Tax, on_delete=models.CASCADE, related_name='dues')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255)
    due_date = models.DateField()
    paid_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=TaxDueStatus.choices, default=TaxDueStatus.PENDING)

    def __str__(self):
        return f"{self.citizen.get_full_name()} - {self.tax.name} - {self.amount}"

    class Meta:
        verbose_name = "Tax Due"
        verbose_name_plural = "Tax Dues"
