from io import BytesIO

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.db import models
from django.core.validators import FileExtensionValidator, MinLengthValidator
from PIL import Image
from .helpers.image_compresor import ImageCompresor

class Category(models.Model):
    name = models.CharField(max_length=199, validators=[MinLengthValidator(3)])


class Cetegories(models.Model):
    name = models.CharField(max_length=64, unique=True)

    class Meta:
        db_table = 'cetegories'

    def __str__(self):
        return self.name

class Product(models.Model):
    title = models.CharField(max_length=199, validators=[MinLengthValidator(3)])
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cetegory = models.ForeignKey('Cetegories', on_delete=models.CASCADE, null=True)
    image = models.ImageField(upload_to='products/', null=True, validators=[FileExtensionValidator(allowed_extensions=['jpg','jpeg', 'png', 'webp'])])
    amount = models.PositiveIntegerField(default=0)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)

    class Meta:
        db_table = 'product'

    def __str__(self):
        return self.title

    def clean(self):
        if self.price and self.discounted_price:
            if self.discounted_price > self.price:
                raise ValidationError({'discounte_price':'Discounted price cannot be greater than the price'})

    def save(self, *args, **kwargs):
        if self.image:
            compressor = ImageCompresor()
            compressed = compressor.compress(self.image)
            self.image.save(f"{self.image.name.split('.')[0]}.webp", compressed, save=False)
        super().save(*args, **kwargs)

class ProductImage(models.Model):
    product = models.ForeignKey("Product", on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/',
                              validators=[FileExtensionValidator(allowed_extensions=['jpg','jpeg', 'png', 'webp'])]
                              ,null=True)

    def save(self, *args, **kwargs):
        if self.image:
            compressor = ImageCompresor()
            compressed = compressor.compress(self.image)
            self.image.save(f"{self.image.name.split('.')[0]}.webp", compressed, save=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Image for {self.product.title}"


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=128, validators=[MinLengthValidator(3)])
    country = models.CharField(max_length=32, validators=[MinLengthValidator(3)])
    city = models.CharField(max_length=32, validators=[MinLengthValidator(3)])
    postal_code = models.CharField(max_length=32, validators=[MinLengthValidator(3)])
    phone = models.CharField(max_length=32, validators=[MinLengthValidator(3)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"order #{self.id}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)