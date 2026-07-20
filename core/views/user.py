from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed, Http404
from django.shortcuts import render
from ..models import Product

def user(request,userID):
    return HttpResponse(f'Ovo je koristnik {userID}', status=200)