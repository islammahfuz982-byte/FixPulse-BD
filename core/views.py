from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from .models import UserProfile, TechnicianProfile, ServiceRequest
from .forms import CustomerRegistrationForm, TechnicianRegistrationForm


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


def register_view(request):
    customer_form = CustomerRegistrationForm()
    tech_form = TechnicianRegistrationForm()

    if request.method == 'POST':
        role_type = request.POST.get('role_type')

        if role_type == 'customer':
            customer_form = CustomerRegistrationForm(request.POST)
            if customer_form.is_valid():
                user = customer_form.save(commit=False)
                user.set_password(customer_form.cleaned_data['password'])
                user.save()
                UserProfile.objects.create(
                    user=user,
                    phone=customer_form.cleaned_data['phone'],
                    address=customer_form.cleaned_data['address'],
                    role='customer'
                )
                login(request, user)
                messages.success(request, 'Welcome to FixPulse BD! Customer account created successfully.')
                return redirect('home')

        elif role_type == 'technician':
            tech_form = TechnicianRegistrationForm(request.POST, request.FILES)
            if tech_form.is_valid():
                user = tech_form.save(commit=False)
                user.set_password(tech_form.cleaned_data['password'])
                user.save()
                UserProfile.objects.create(
                    user=user,
                    phone=tech_form.cleaned_data['phone'],
                    address=tech_form.cleaned_data['address'],
                    role='technician'
                )
                TechnicianProfile.objects.create(
                    user=user,
                    specialty=tech_form.cleaned_data['specialty'],
                    experience_years=tech_form.cleaned_data['experience_years'],
                    nid_document=tech_form.cleaned_data.get('nid_document')
                )
                login(request, user)
                messages.success(request, 'Technician profile created! Pending admin verification badge.')
                return redirect('home')

    context = {
        'customer_form': customer_form,
        'tech_form': tech_form,
    }
    return render(request, 'register.html', context)


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password. Please try again.')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')
