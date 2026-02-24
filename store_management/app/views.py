from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import Profile
from django.contrib.auth.decorators import login_required


def landing(request):
    return render(request, 'landing.html')


def login_view(request):
    error = None

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            profile = Profile.objects.get(user=user)

            if profile.role == 'ADMIN':
                return redirect('admin_dashboard')
            elif profile.role == 'MANAGER':
                return redirect('manager_dashboard')
            else:
                return redirect('staff_dashboard')
        else:
            error = "Invalid Credentials"

    return render(request, 'login.html', {'error': error})


@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


@login_required
def manager_dashboard(request):
    return render(request, 'manager_dashboard.html')


@login_required
def staff_dashboard(request):
    return render(request, 'staff_dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('login')