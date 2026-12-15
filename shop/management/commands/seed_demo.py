from decimal import Decimal
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from rest_framework.authtoken.models import Token
from shop.models import Category, Order, Product, Review

class Command(BaseCommand):
    help = "Seed demo categories, products, user, order and review"

    def handle(self, *args, **options):
        phones, _ = Category.objects.get_or_create(name="Phones", defaults={"description": "Smartphones"})
        audio, _ = Category.objects.get_or_create(name="Audio", defaults={"description": "Headphones and speakers"})
        home, _ = Category.objects.get_or_create(name="Home Appliances", defaults={"description": "Home devices"})
        data = [
            ("Nova X5 Phone", "6.5 inch smartphone with 128GB storage", "18999.00", 20, phones),
            ("Pixel Lite Phone", "Budget smartphone with great camera", "24999.00", 15, phones),
            ("EchoPods Earbuds", "Wireless earbuds with charging case", "3499.00", 50, audio),
            ("BoomBox Speaker", "Portable bluetooth speaker", "4999.00", 30, audio),
            ("Air Fryer Pro", "5L digital air fryer", "8999.00", 12, home),
            ("Smart Blender", "800W blender with glass jar", "5999.00", 18, home),
            ("Phone Case Shield", "Shockproof phone case", "499.00", 100, phones),
        ]
        products = {}
        for name, desc, price, stock, cat in data:
            p, _ = Product.objects.get_or_create(name=name, defaults={
                "description": desc, "price": Decimal(price), "stock": stock, "category": cat})
            products[name] = p
        user, created = User.objects.get_or_create(username="demo", defaults={"email": "demo@example.com"})
        if created:
            user.set_password("Demo@12345"); user.save()
        token, _ = Token.objects.get_or_create(user=user)
        Order.objects.get_or_create(user=user, product=products["EchoPods Earbuds"],
            defaults={"quantity": 2, "total_price": Decimal("6998.00")})
        Review.objects.get_or_create(product=products["Nova X5 Phone"], user=user,
            defaults={"rating": 5, "comment": "Great value phone."})
        self.stdout.write(self.style.SUCCESS(
            f"Seeded {Category.objects.count()} categories, {Product.objects.count()} products. "
            f"Demo user: demo / Demo@12345 (local only), token: {token.key}"))
