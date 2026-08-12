import random
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from faker import Faker
from core.models import Order, OrderItem, Product



class Command(BaseCommand):
    help = 'Seed orders'
    def handle(self, *args, **kwargs):
        faker = Faker()
        products = Product.objects.all()

        for _ in range(20):
            order = Order.objects.create(
                user=random.choice(User.objects.all()),
                full_name=faker.name(),
                country=faker.country(),
                city=faker.city(),
                postal_code=faker.postcode(),
                phone=faker.phone_number(),
            )
            for _ in range(random.randint(1, 5)):
                product = random.choice(products)

                OrderItem.objects.create(
                    quantity=random.randint(1, 5),
                    price=product.price,
                    order=order,
                    product=product,
                )
        self.stdout.write(self.style.SUCCESS('Successfully created orders'))