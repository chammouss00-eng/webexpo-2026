from django.db import models
from auth.models import Citizen

class VehicleStatus(models.TextChoices):
    REGISTERED = 'registered', 'Registered'
    SUSPENDED = 'suspended', 'Suspended'
    EXPIRED = 'expired', 'Expired'
    CANCELLED = 'cancelled', 'Cancelled'

class Vehicle(models.Model):
    owner = models.ForeignKey(Citizen, on_delete=models.CASCADE, related_name='vehicles')
    registration_number = models.CharField(max_length=20, unique=True)
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    color = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=VehicleStatus.choices, default=VehicleStatus.REGISTERED)
    registration_date = models.DateField(auto_now_add=True)
    expiry_date = models.DateField()

    def __str__(self):
        return f"{self.registration_number} - {self.make} {self.model}"

class TransportDueStatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    PAID = 'paid', 'Paid'
    OVERDUE = 'overdue', 'Overdue'
    CANCELLED = 'cancelled', 'Cancelled'

class TransportDue(models.Model):
    citizen = models.ForeignKey(Citizen, on_delete=models.CASCADE, related_name='transport_dues')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, null=True, blank=True, related_name='dues')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255)
    due_date = models.DateField()
    paid_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=TransportDueStatus.choices, default=TransportDueStatus.PENDING)

    def __str__(self):
        return f"{self.citizen.get_full_name()} - {self.description} - {self.amount}"

