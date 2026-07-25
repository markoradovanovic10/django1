from django.db import models

class Cetegories(models.Model):
    name = models.CharField(max_length=64, unique=True)

    class Meta:
        db_table = 'cetegories'

    def __str__(self):
        return self.name

class Product(models.Model):
    title = models.CharField(max_length=199)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cetegory = models.ForeignKey('Cetegories', on_delete=models.CASCADE, null=True)
    image = models.ImageField(upload_to='products/', null=True)
    amount = models.PositiveIntegerField(default=0)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)

    class Meta:
        db_table = 'product'

    def __str__(self):
        return self.title
