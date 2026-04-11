from django.contrib import admin
from .models import HealthInsuranceProvider, HealthInsurance


@admin.register(HealthInsuranceProvider)
class HealthInsuranceProviderAdmin(admin.ModelAdmin):
    list_display = ('name', 'name_arabic', 'contact_number', 'status')
    list_filter = ('status',)
    search_fields = ('name', 'name_arabic', 'contact_number', 'email')
    fieldsets = (
        ('General Information', {
            'fields': ('name', 'name_arabic')
        }),
        ('Contact Information', {
            'fields': ('contact_number', 'email')
        }),
        ('Status & Details', {
            'fields': ('status', 'description')
        }),
    )


@admin.register(HealthInsurance)
class HealthInsuranceAdmin(admin.ModelAdmin):
    list_display = ('policy_number', 'citizen', 'provider', 'coverage_type', 'status', 'enrollment_date', 'expiry_date', 'premium_amount')
    list_filter = ('status', 'coverage_type', 'provider', 'enrollment_date', 'expiry_date')
    search_fields = ('policy_number', 'policy_number_arabic', 'citizen__first_name', 'citizen__last_name', 'provider__name')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Citizen & Provider', {
            'fields': ('citizen', 'provider')
        }),
        ('Policy Information', {
            'fields': ('policy_number', 'policy_number_arabic', 'coverage_type')
        }),
        ('Dates', {
            'fields': ('enrollment_date', 'expiry_date')
        }),
        ('Premium', {
            'fields': ('premium_amount',)
        }),
        ('Status & Description', {
            'fields': ('status', 'description')
        }),
        ('System Information', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
