from django.http import HttpResponse
from django.contrib.auth.models import User
from core.forms.register_form import RegisterForm
from django.shortcuts import render



def register(request):
    register_form = RegisterForm()
    return render(request, 'register.html', {'register_form': register_form})

def register_user(request):
    register_form = RegisterForm(request.POST)
    if register_form.is_valid():
        user= User.objects.create_user(
            username=register_form.cleaned_data['username'],
            email=register_form.cleaned_data['email'],
            password=register_form.cleaned_data['password']
        )
        user.save()
        return render(request, 'register.html', {'register_form': 'user created'})
    else:
        HttpResponse("register_form.errors")
