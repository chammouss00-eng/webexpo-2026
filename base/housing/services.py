from django.core.paginator import Paginator
from .models import HousingApplication

class HousingService:
    @staticmethod
    def get_applications_context(user_id, request_GET):
        page_number = request_GET.get('page', 1)
        status_filter = request_GET.get('status', '')
        formula_filter = request_GET.get('formula', '')

        applications = HousingApplication.objects.filter(user_id=user_id).order_by('-application_date', '-id')
        
        # Generate some mock data if empty
        if not applications.exists():
            HousingApplication.objects.create(user_id=user_id, dossier_number='1600-AADL-2024', housing_formula='AADL', status='Under Review', notes='يرجى انتظار المعالجة النهائية للملف.')
            HousingApplication.objects.create(user_id=user_id, dossier_number='LPA-164-908', housing_formula='LPA', status='Registered', notes='تم تسجيل الطلب بنجاح.')
            for i in range(1, 15):
                HousingApplication.objects.create(user_id=user_id, dossier_number=f'LPP-100-{i}', housing_formula='LPP', status='Registered')
            applications = HousingApplication.objects.filter(user_id=user_id).order_by('-application_date', '-id')

        # Apply Backend Filters
        if status_filter:
            applications = applications.filter(status=status_filter)
        if formula_filter:
            applications = applications.filter(housing_formula=formula_filter)
            
        applications = applications.only('id', 'dossier_number', 'housing_formula', 'application_date', 'status', 'notes')

        # Pagination
        paginator = Paginator(applications, 5) # 5 per page to show pagination effect
        page_obj = paginator.get_page(page_number)
        
        # Statistics
        total_count = HousingApplication.objects.filter(user_id=user_id).count()
        in_review_count = HousingApplication.objects.filter(user_id=user_id, status='Under Review').count()
        approved_count = HousingApplication.objects.filter(user_id=user_id, status='Approved').count()
        
        return {
            'page_obj': page_obj,
            'current_status': status_filter,
            'current_formula': formula_filter,
            'formulas': HousingApplication.housing_formula_choices,
            'statuses': HousingApplication.status_choices,
            'total_count': total_count,
            'in_review_count': in_review_count,
            'approved_count': approved_count,
        }
