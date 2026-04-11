from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Vehicle, TransportDue
from .forms import VehicleRegistrationForm
from auth.models import Citizen

def transport_dues(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    citizen = get_object_or_404(Citizen, id=user_id)
    dues = TransportDue.objects.filter(citizen=citizen).order_by('-due_date')
    return render(request, 'transport/transport_dues.html', {'dues': dues})

def register_vehicle(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    citizen = get_object_or_404(Citizen, id=user_id)
    if request.method == 'POST':
        form = VehicleRegistrationForm(request.POST)
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.owner = citizen
            vehicle.save()
            messages.success(request, 'Vehicle registered successfully!')
            return redirect('transport:my_vehicles')
    else:
        form = VehicleRegistrationForm()
    return render(request, 'transport/register_vehicle.html', {'form': form})

def my_vehicles(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    citizen = get_object_or_404(Citizen, id=user_id)
    vehicles = Vehicle.objects.filter(owner=citizen)
    today = timezone.now().date()
    return render(request, 'transport/my_vehicles.html', {'vehicles': vehicles, 'today': today})
