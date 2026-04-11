from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Citizen, Kyc
from .services import AuthBaseService, KYCservice

def register(request):
    if request.session.get('user_id'):
        return redirect('dashboard')
    if request.method == 'POST':
        id_number = request.POST.get('id_number')
        phone_number = request.POST.get('phone_number')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Validate required fields
        if not all([id_number, phone_number, email, password]):
            messages.error(request, 'All fields are required.')
            return render(request, 'auth/register.html')
        
        # Check for existing user
        auth_service = AuthBaseService(Citizen)
        if auth_service.get_user({'email': email}):
            messages.error(request, 'Email already registered.')
            return render(request, 'auth/register.html')
        if auth_service.get_user({'id_number': id_number}):
            messages.error(request, 'ID Number already registered.')
            return render(request, 'auth/register.html')
        
        user = auth_service.create_user(
            id_number=id_number,
            phone_number=phone_number,
            email=email,
            password=password
        )
        if user:
            messages.success(request, 'Registration successful!')
            return redirect('login')
        else:
            messages.error(request, 'Registration failed. Please try again.')
    return render(request, 'auth/register.html')

def login(request):
    if request.session.get('user_id'):
        return redirect('dashboard')
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        auth_service = AuthBaseService(Citizen)
        user = auth_service.authenticate_user(email, password)
        if user:
            request.session['user_id'] = user.id
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials.')
    return render(request, 'auth/login.html')

def dashboard(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    auth_service = AuthBaseService(Citizen)
    user = auth_service.get_user({'id': user_id})
    kyc_service = KYCservice(Kyc)
    kyc_status = kyc_service.get_kyc_status(user)
    
    context = {
        'user': user,
        'kyc_status': kyc_status,
    }
    return render(request, 'auth/dashboard.html', context)

def kyc_upload(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    auth_service = AuthBaseService(Citizen)
    user = auth_service.get_user({'id': user_id})
    
    if request.method == 'POST':
        document = request.FILES.get('document')
        kyc_service = KYCservice(Kyc)
        kyc = kyc_service.upload_kyc_document(user, document)
        if kyc:
            messages.success(request, 'Document uploaded successfully!')
        else:
            messages.error(request, 'Upload failed.')
        return redirect('dashboard')
    
    return render(request, 'auth/kyc_upload.html')

def profile(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    auth_service = AuthBaseService(Citizen)
    user = auth_service.get_user({'id': user_id})
    
    return render(request, 'auth/profile.html', {'user': user})

def logout(request):
    request.session.flush()
    return redirect('login')


def notifications(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    from .models import Notification
    from django.http import JsonResponse

    user = Citizen.objects.filter(id=user_id).first()
    if not user:
        return redirect('login')

    # Mark all as read when page is opened
    if request.method == 'POST':
        notif_id = request.POST.get('notif_id')
        if notif_id:
            Notification.objects.filter(id=notif_id, citizen=user).update(is_read=True)
        else:
            Notification.objects.filter(citizen=user, is_read=False).update(is_read=True)
        return JsonResponse({'status': 'ok'})

    notifs = Notification.objects.filter(citizen=user)
    unread_count = notifs.filter(is_read=False).count()

    return render(request, 'auth/notifications.html', {
        'user': user,
        'notifications': notifs,
        'unread_count': unread_count,
    })
