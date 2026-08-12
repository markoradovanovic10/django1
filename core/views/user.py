from django.contrib.auth import get_user_model
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed, Http404
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from core.forms.register_form import RegisterForm
from core.models import Order
from ..models import Product

def user(request,userID):
    return HttpResponse(f'Ovo je koristnik {userID}', status=200)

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
        return redirect('login_page')

def user_profile(request):
    try:
        order = Order.objects.filter(user=request.user).order_by('-created_at')
    except Order.DoesNotExist:
        return redirect('login_page')

    return render(request, 'profile.html',{
        'user':request.user,
        'orders':order} )

def update_profile(request):
    if request.method == 'POST':
        user = get_user_model()
        user_update = user.objects.get(username=request.user.username)
        user_update.first_name = request.POST['first_name']
        user_update.last_name = request.POST['last_name']
        user_update.email =request.POST['email']
        user_update.save()
        return redirect('user_profile')

