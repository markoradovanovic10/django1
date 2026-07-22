from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed, Http404
from django.shortcuts import render
from ..models import Product

def product(request, name):
    try:
        product = Product.objects.get(title=name)
    except Product.DoesNotExist:
        return HttpResponseNotFound("Product does not exist")

    return render(request, 'product.html', context={'product': product})
@login_required
def prodcut_create(request):
    return render(request, 'product_create.html')

@login_required
def save_products(request):
    if request.method != "POST":
        return HttpResponseNotAllowed("This method is not allowed")

    title = request.POST.get("title")
    price = request.POST.get("price")
    description = request.POST.get("description")

    if not title:
        return HttpResponse("Title is required", status=400)
    if not price:
        return HttpResponse("Price is required", status=400)
    if not description:
        return HttpResponse("Description is required", status=400)

    product = Product(title=title, price=price, description=description)
    product.save()

    return HttpResponse(f'title {title}, price: {price}, descriptio: {description}', status=201)

