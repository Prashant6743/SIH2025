

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import VGPUser

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            # Redirect based on role
            if user.role == "student":
                return redirect("student_dashboard")
            elif user.role == "staff":
                return redirect("staff_dashboard")
            else:
                return redirect("admin_dashboard")
        else:
            messages.error(request, "Invalid credentials")
    
    return render(request, "accounts/login.html")

def logout_view(request):
    logout(request)
    return redirect("login")
