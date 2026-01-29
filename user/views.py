from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Create your views here.
def index(request):
    if request.method == 'POST':
        username = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("homepage")
        else:
            messages.error(request, "Invalid email or password")

    return render(request, 'user/login.html')

def register(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password1')
        confirm_password = request.POST.get('password2')

        if password != confirm_password:
            messages.error(request, "Password did not match")
            return render(request, 'user/register.html')
        
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered")
            return render(request, 'user/login.html')

        user = User.objects.create_user(username=email, email=email, password=password, first_name=name)

        user.save()

        messages.success(request, "Account Created Successfully")
        return redirect("indexpage")
    return render(request, 'user/register.html')

@login_required(login_url='indexpage')
def home(request):
    return render(request, 'user/home.html')

def logout_view(request):
    logout(request)
    return redirect("indexpage")