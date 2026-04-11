from datetime import date
from django.db.models import Q
from .models import HealthInsurance, HealthInsuranceStatus


class HealthInsuranceService:
    @staticmethod
    def get_active_health_insurance(user_id):
        """Get active health insurance policies for a user"""
        return HealthInsurance.objects.filter(
            citizen_id=user_id,
            status=HealthInsuranceStatus.ACTIVE,
            expiry_date__gte=date.today()
        ).select_related('provider').order_by('-enrollment_date')

    @staticmethod
    def get_health_insurance_summary(user_id):
        """Get comprehensive health insurance status summary for a user"""
        policies = HealthInsurance.objects.filter(
            citizen_id=user_id
        ).select_related('provider')
        
        active_policies = policies.filter(
            status=HealthInsuranceStatus.ACTIVE,
            expiry_date__gte=date.today()
        )
        
        expired_policies = policies.filter(
            Q(status=HealthInsuranceStatus.EXPIRED) |
            (Q(status=HealthInsuranceStatus.ACTIVE) & Q(expiry_date__lt=date.today()))
        )
        
        total_premium = sum(p.premium_amount for p in policies)
        
        return {
            'total_policies': policies.count(),
            'active_policies': active_policies.count(),
            'expired_policies': expired_policies.count(),
            'pending_policies': policies.filter(status=HealthInsuranceStatus.PENDING).count(),
            'suspended_policies': policies.filter(status=HealthInsuranceStatus.SUSPENDED).count(),
            'total_premium_amount': total_premium,
            'is_covered': active_policies.exists(),
        }

    @staticmethod
    def get_active_health_insurance_summary(user_id):
        """Get summary of active policies only"""
        active_policies = HealthInsurance.objects.filter(
            citizen_id=user_id,
            status=HealthInsuranceStatus.ACTIVE,
            expiry_date__gte=date.today()
        ).select_related('provider')
        
        total_premium = sum(p.premium_amount for p in active_policies)
        
        return {
            'active_policies': active_policies.count(),
            'total_premium_amount': total_premium,
            'policies': active_policies,
        }

    @staticmethod
    def get_expired_health_insurance(user_id):
        """Get expired health insurance policies"""
        return HealthInsurance.objects.filter(
            citizen_id=user_id,
        ).filter(
            Q(status=HealthInsuranceStatus.EXPIRED) |
            (Q(status=HealthInsuranceStatus.ACTIVE) & Q(expiry_date__lt=date.today()))
        ).select_related('provider').order_by('-expiry_date')

    @staticmethod
    def get_pending_health_insurance(user_id):
        """Get pending health insurance policies"""
        return HealthInsurance.objects.filter(
            citizen_id=user_id,
            status=HealthInsuranceStatus.PENDING
        ).select_related('provider').order_by('-enrollment_date')

    @staticmethod
    def get_health_insurance_by_id(policy_id, user_id):
        """Get specific health insurance policy by ID (with user verification)"""
        try:
            return HealthInsurance.objects.select_related('provider', 'citizen').get(
                id=policy_id,
                citizen_id=user_id
            )
        except HealthInsurance.DoesNotExist:
            return None

    @staticmethod
    def is_user_covered(user_id):
        """Check if user has active health insurance coverage"""
        return HealthInsurance.objects.filter(
            citizen_id=user_id,
            status=HealthInsuranceStatus.ACTIVE,
            expiry_date__gte=date.today()
        ).exists()

    @staticmethod
    def get_active_policies_count(user_id):
        """Get count of active policies"""
        return HealthInsurance.objects.filter(
            citizen_id=user_id,
            status=HealthInsuranceStatus.ACTIVE,
            expiry_date__gte=date.today()
        ).count()

    @staticmethod
    def get_expiring_soon_health_insurance(user_id, days=30):
        """Get health insurance policies expiring within specified days"""
        from datetime import timedelta
        expiry_threshold = date.today() + timedelta(days=days)
        
        return HealthInsurance.objects.filter(
            citizen_id=user_id,
            status=HealthInsuranceStatus.ACTIVE,
            expiry_date__lte=expiry_threshold,
            expiry_date__gte=date.today()
        ).select_related('provider').order_by('expiry_date')
