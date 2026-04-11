from django.contrib import admin
from .models import Vehicle, TransportDue

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['registration_number', 'make', 'model', 'owner', 'status', 'expiry_date']
    list_filter = ['status', 'make', 'expiry_date']
    search_fields = ['registration_number', 'make', 'model', 'owner__email']

@admin.register(TransportDue)
class TransportDueAdmin(admin.ModelAdmin):
    list_display = ['citizen', 'vehicle', 'description', 'amount', 'status', 'due_date']
    list_filter = ['status', 'due_date']
    search_fields = ['citizen__email', 'description', 'vehicle__registration_number']
