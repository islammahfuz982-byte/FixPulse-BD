from django.shortcuts import render
from .models import TechnicianProfile, ServiceRequest


def home(request):
    total_technicians = TechnicianProfile.objects.filter(is_verified=True).count()
    open_requests = ServiceRequest.objects.filter(status='open').count()
    resolved_requests = ServiceRequest.objects.filter(status='resolved').count()
    context = {
        'total_technicians': total_technicians,
        'open_requests': open_requests,
        'resolved_requests': resolved_requests,
    }
    return render(request, 'home.html', context)