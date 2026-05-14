from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, LoginForm

def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        if user.role == 'coach':
            return render(request, 'coach/coach_code.html', {'code': user.coach_code})
        return redirect('login')
    return render(request, 'register.html', {'form': form})


def login_view(request):
    form = LoginForm(request.POST or None)
    error = None

    if form.is_valid():
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']
        coach_code = form.cleaned_data['coach_code']

        user = authenticate(username=username, password=password)

        if user:
            if user.role == 'coach' and user.coach_code != coach_code:
                error = "Špatný trenérský kód"
            else:
                login(request, user)
                return redirect('dashboard')
        else:
            error = "Špatné přihlašovací údaje"

    return render(request, 'login.html', {'form': form, 'error': error})

def logout_view(request):
    logout(request)
    return redirect('home')
