"""
URL configuration for prviprojekat project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf import settings
from django.urls import re_path
from django.views.static import serve
from django.contrib import admin
from django.urls import path
from core.views.general import home
from core.views.general import about
from core.views.user import user, register, register_user, user_profile, update_profile

from core.views.product import prodcut_create
from core.views.product import save_products
from core.views.product import product

from django.contrib.auth import views as auth_views

from core.views.shopping_cart import add_to_cart, show_cart, delete_from_cart, show_order_form, finish_order, show_order
urlpatterns = [
    path('', home, name='home_page'),
    path('about/', about),
    path('proizvod/product.html/<str:name>', product, name="product_page"),
    path('korisnik/<int:id>', user),
    path('admin/proizvodi/create', prodcut_create),
    path('admin/proizvodi/save', save_products),

    path('login/', auth_views.LoginView.as_view(template_name="auth/login.html", next_page="/"), name='login_page'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout_action'),

    path('admin/', admin.site.urls),
    path('cart/add/<int:product_id>', add_to_cart, name="add_to_cart"),
    path('cart/show', show_cart, name='cart_details'),
    path('cart/delete/<int:product_id>', delete_from_cart, name='cart_delete'),
    path('cart/show-order-form', show_order_form, name='show_order_form'),
    path('cart/order/finish', finish_order, name='finish_order'),
    path('register/', register, name='register_page'),
    path('register/save', register_user, name='register_user'),
    path('user/', user_profile, name='user_profile'),
    path('user/update_user', update_profile, name='update_profile'),
    path('order/<int:order_id>', show_order, name='show_order'),

    re_path(r'media/(?P<path>.*)$', serve, {
        'document_root': settings.MEDIA_ROOT
    }),
]
