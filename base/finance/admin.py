from django.contrib import admin
from .models import Tax, TaxDue

@admin.register(Tax)
class TaxAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_arabic', 'rate', 'jurisdiction', 'status', 'effective_start_date']
    list_filter = ['status', 'jurisdiction', 'effective_start_date']
    search_fields = ['name', 'name_arabic', 'description']
    readonly_fields = ['id']

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'name_arabic', 'rate', 'jurisdiction')
        }),
        ('Dates and Status', {
            'fields': ('effective_start_date', 'effective_end_date', 'status')
        }),
        ('Additional Information', {
            'fields': ('description',)
        }),
    )

@admin.register(TaxDue)
class TaxDueAdmin(admin.ModelAdmin):
    list_display = ['citizen', 'tax', 'amount', 'due_date', 'status', 'paid_date']
    list_filter = ['status', 'due_date', 'paid_date', 'tax__jurisdiction']
    search_fields = ['citizen__email', 'citizen__id_number', 'tax__name', 'description']
    readonly_fields = ['id']

    fieldsets = (
        ('Basic Information', {
            'fields': ('citizen', 'tax', 'amount', 'description')
        }),
        ('Dates and Status', {
            'fields': ('due_date', 'paid_date', 'status')
        }),
    )
