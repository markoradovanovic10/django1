from django.core.management.base import BaseCommand
from faker import Faker
from core.models import Product, Cetegories


class Command(BaseCommand):
    help = 'Seed the database with dummy products'

    def handle(self, *args, **kwargs):
        faker = Faker()

        for _ in range(20):
            Product.objects.create(
                title=faker.word(),
                price=round(faker.random_number(digits=3), 2),
                description=faker.sentence(),
                cetegory=Cetegories.objects.get(id=1),
                image="products/maliprinc.webp",
                amount=faker.random_number(digits=2),

            )

        self.stdout.write(self.style.SUCCESS('Successfully created products'))
