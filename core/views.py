from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed
from django.shortcuts import render
products = {
        "MacBook Air 2025": {
            "price": 1800,
            "description": "Apple MacBook Air 2025 with M4 chip"
        },
        "Dell XPS 15": {
            "price": 1700,
            "description": "Dell XPS 15 laptop with Intel Core Ultra processor"
        },
        "Lenovo ThinkPad X1 Carbon": {
            "price": 1900,
            "description": "Business laptop with lightweight carbon fiber design"
        },
        "HP Spectre x360": {
            "price": 1600,
            "description": "Convertible 2-in-1 laptop with touchscreen display"
        },
        "ASUS ROG Zephyrus G16": {
            "price": 2200,
            "description": "High-performance gaming laptop"
        },
        "Acer Swift Go 14": {
            "price": 950,
            "description": "Portable ultrabook for everyday productivity"
        },
        "Microsoft Surface Laptop 7": {
            "price": 1500,
            "description": "Premium Windows laptop with AI features"
        },
        "Samsung Galaxy Book5 Pro": {
            "price": 1400,
            "description": "Thin and light laptop with AMOLED display"
        },
        "Razer Blade 16": {
            "price": 2800,
            "description": "Gaming and content creation laptop"
        },
        "Framework Laptop 13": {
            "price": 1200,
            "description": "Modular and repairable laptop"
        }
    }
def home(request):

    context = {
        "products": products
    }
    return render(request, 'index.html', context)

def about(request):
    return HttpResponse("Error happen while serving this page", status=404)

def product(request, name):

    productsa = products.get(name)
    if name not in products:
        return HttpResponseNotFound(f'Product {name} ne postoji')

    context = {
        "product": productsa
    }

    return render(request, 'product.html', context)



def user(request,userID):
    return HttpResponse(f'Ovo je koristnik {userID}', status=200)

def prodcut_create(request):
        return render(request, 'product_create.html')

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
    
    return HttpResponse(f'title {title}, price: {price}, descriptio: {description}', status=201)

