from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from datetime import date
from .models import AdministrativeDocument
from auth.models import Citizen


def _get_user(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return None
    return Citizen.objects.filter(id=user_id).first()


def _full_name(citizen):
    parts = [citizen.first_name or '', citizen.last_name or '']
    full = ' '.join(p for p in parts if p).strip()
    return full or citizen.email


ICONS = {
    'residence_certificate':      '🏠',
    'family_certificate':         '👨‍👩‍👧',
    'lost_documents_declaration': '📝',
    'insurance_id':               '🛡️',
}


def my_documents(request):
    user = _get_user(request)
    if not user:
        return redirect('login')

    docs = AdministrativeDocument.objects.filter(user=user).order_by('-issued_date')
    today = date.today()

    enriched = []
    for doc in docs:
        expired = doc.expiration_date < today
        enriched.append({
            'obj':      doc,
            'icon':     ICONS.get(doc.document_type, '📄'),
            'expired':  expired,
            'days_left': (doc.expiration_date - today).days if not expired else 0,
        })

    return render(request, 'administrative/my_documents.html', {
        'documents':    enriched,
        'user':         user,
        'total':        docs.count(),
        'active_count': docs.filter(expiration_date__gte=today).count(),
    })


def document_detail(request, document_id):
    user = _get_user(request)
    if not user:
        return redirect('login')

    document = get_object_or_404(AdministrativeDocument, id=document_id, user=user)
    today    = date.today()
    expired  = document.expiration_date < today

    return render(request, 'administrative/document_detail.html', {
        'document':  document,
        'user':      user,
        'icon':      ICONS.get(document.document_type, '📄'),
        'expired':   expired,
        'days_left': (document.expiration_date - today).days if not expired else 0,
        'full_name': _full_name(user),
    })
