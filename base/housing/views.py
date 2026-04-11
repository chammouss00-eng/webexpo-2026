from django.shortcuts import render, redirect
from .services import HousingService

def application_list(request):
    """View for listing housing applications (Preview only) with filters and pagination."""
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    context = HousingService.get_applications_context(user_id, request.GET)

    return render(request, 'housing/application_list.html', context)


