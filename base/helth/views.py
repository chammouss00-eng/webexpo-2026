from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .services import HealthInsuranceService


def health_insurance_status(request):
    """Display health insurance status dashboard"""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    summary = HealthInsuranceService.get_health_insurance_summary(user_id)
    active_policies = HealthInsuranceService.get_active_health_insurance(user_id)
    expiring_soon = HealthInsuranceService.get_expiring_soon_health_insurance(user_id, days=30)
    
    context = {
        'summary': summary,
        'active_policies': active_policies,
        'expiring_soon': expiring_soon,
    }
    return render(request, 'helth/health_insurance_status.html', context)


def active_health_insurance(request):
    """Display active health insurance policies"""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    policies = HealthInsuranceService.get_active_health_insurance(user_id)
    summary = HealthInsuranceService.get_active_health_insurance_summary(user_id)
    
    context = {
        'policies': policies,
        'summary': summary,
    }
    return render(request, 'helth/active_health_insurance.html', context)


def all_health_insurance(request):
    """Display all health insurance policies"""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    from .models import HealthInsurance
    all_policies = HealthInsurance.objects.filter(
        citizen_id=user_id
    ).select_related('provider').order_by('-enrollment_date')
    
    context = {
        'policies': all_policies,
    }
    return render(request, 'helth/all_health_insurance.html', context)
