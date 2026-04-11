from django.db import models

class HousingApplication(models.Model):
    user_id = models.IntegerField()
    dossier_number = models.CharField(max_length=50, verbose_name="رقم الملف")
    housing_formula_choices = [
        ('AADL', 'وكالة عدل (AADL)'),
        ('LPP', 'ترقوي عمومي (LPP)'),
        ('LPA', 'ترقوي مدعم (LPA)'),
        ('SOCIAL', 'سكن اجتماعي (Social)'),
    ]
    housing_formula = models.CharField(max_length=20, choices=housing_formula_choices, default='AADL', verbose_name="صيغة السكن")
    application_date = models.DateField(auto_now_add=True)
    
    status_choices = [
        ('Registered', 'مسجل (Registered)'),
        ('Under Review', 'قيد المعالجة (Under Review)'),
        ('Approved', 'مقبول (Approved)'),
        ('Payment Due', 'استدعاء للدفع (Payment Due)'),
        ('Rejected', 'مرفوض (Rejected)'),
    ]
    status = models.CharField(max_length=50, choices=status_choices, default='Registered', verbose_name="الحالة")
    notes = models.TextField(blank=True, null=True, verbose_name="ملاحظات")

    def __str__(self):
        return f"{self.dossier_number} - {self.get_housing_formula_display()}"

