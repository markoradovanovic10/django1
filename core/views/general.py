from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed, Http404
from django.shortcuts import render
from ..models import Product

def home(request):

    context = {
        "products": Product.objects.order_by('-id')[:9]
    }
    return render(request, 'index.html', context)

def about(request):
    return HttpResponse("Error happen while serving this page", status=404)