from tkinter.constants import YES

from django.contrib import admin

from .models import Product
from .models import Cetegories
from .models import ProductImage
from django.utils.html import format_html
from PIL import Image

class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'in_stock', 'price', 'image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50"/>', obj.image.url)
        else:
            return "No image found"
    def in_stock(self, obj):
        if obj.amount > 1:
            return "YES"
        else:
            return "NO"

# Register your models here.
admin.site.register(Product, ProductAdmin)
admin.site.register(Cetegories)
admin.site.register(ProductImage)
