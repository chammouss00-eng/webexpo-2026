from django.shortcuts import render, redirect
from .services import TaxService


def tax_list(request):
    """View for listing unpaid tax dues."""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    context = TaxService.get_unpaid_taxes_summary(user_id)
    return render(request, 'finance/tax_list.html', context)


def unpaid_taxes(request):
    """View for displaying detailed unpaid taxes."""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    context = TaxService.get_unpaid_taxes_summary(user_id)
    return render(request, 'finance/tax_list.html', context)