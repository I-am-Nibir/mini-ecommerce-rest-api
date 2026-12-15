from decimal import Decimal
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase
from .models import Category, Order, Product

class MiniEcommerceAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user("alice", password="Pass@12345")
        self.other = User.objects.create_user("bob", password="Pass@12345")
        self.token = Token.objects.create(user=self.user)
        self.phones = Category.objects.create(name="Phones")
        self.audio = Category.objects.create(name="Audio")
        self.phone = Product.objects.create(name="Nova Phone", description="smartphone",
            price=Decimal("10000.00"), stock=10, category=self.phones)
        self.buds = Product.objects.create(name="Echo Buds", price=Decimal("3000.00"),
            stock=5, category=self.audio)
        for i in range(5):
            Product.objects.create(name=f"Gadget {i}", price=Decimal(1000 + i * 500),
                stock=3, category=self.audio)

    def auth(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")

    def test_category_crud_and_public_read_protected_write(self):
        self.assertEqual(self.client.get("/api/categories/").status_code, 200)
        self.assertEqual(self.client.post("/api/categories/", {"name": "X"}, format="json").status_code, 401)
        self.auth()
        r = self.client.post("/api/categories/", {"name": "Gaming"}, format="json")
        self.assertEqual(r.status_code, 201)
        cid = r.data["id"]
        self.assertEqual(self.client.get(f"/api/categories/{cid}/").data["name"], "Gaming")
        self.assertEqual(self.client.patch(f"/api/categories/{cid}/", {"name": "Gaming Gear"}, format="json").status_code, 200)
        self.assertEqual(self.client.delete(f"/api/categories/{cid}/").status_code, 204)
        self.assertEqual(self.client.get(f"/api/categories/{cid}/").status_code, 404)

    def test_product_crud_and_validation(self):
        self.auth()
        r = self.client.post("/api/products/", {"name": "Tablet", "description": "10 inch",
            "price": "15000.00", "stock": 4, "category": self.phones.id}, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["category_name"], "Phones")
        pid = r.data["id"]
        self.assertEqual(self.client.patch(f"/api/products/{pid}/", {"price": "14000.00"}, format="json").data["price"], "14000.00")
        bad = self.client.post("/api/products/", {"name": "Bad", "price": "-5", "stock": 1,
            "category": self.phones.id}, format="json")
        self.assertEqual(bad.status_code, 400)
        self.assertEqual(self.client.delete(f"/api/products/{pid}/").status_code, 204)

    def test_search_filter_ordering_pagination_and_alias(self):
        r = self.client.get("/products/?search=phone")  # assignment example URL
        names = [p["name"] for p in r.data["results"]]
        self.assertIn("Nova Phone", names)
        r = self.client.get(f"/api/products/?category={self.phones.id}")
        self.assertTrue(all(p["category"] == self.phones.id for p in r.data["results"]))
        r = self.client.get("/api/products/?min_price=2000&max_price=4000")
        self.assertTrue(all(2000 <= float(p["price"]) <= 4000 for p in r.data["results"]))
        r = self.client.get("/api/products/?ordering=price")
        prices = [float(p["price"]) for p in r.data["results"]]
        self.assertEqual(prices, sorted(prices))
        r = self.client.get("/api/products/?ordering=-price")
        prices = [float(p["price"]) for p in r.data["results"]]
        self.assertEqual(prices, sorted(prices, reverse=True))
        r = self.client.get("/api/products/")
        self.assertEqual(r.data["count"], 7)
        self.assertEqual(len(r.data["results"]), 5)  # PAGE_SIZE
        self.assertIsNotNone(r.data["next"])
        self.assertEqual(len(self.client.get(r.data["next"]).data["results"]), 2)

    def test_token_login_and_register(self):
        r = self.client.post("/api/auth/login/", {"username": "alice", "password": "Pass@12345"}, format="json")
        self.assertEqual(r.status_code, 200); self.assertIn("token", r.data)
        self.assertEqual(self.client.post("/api/auth/login/",
            {"username": "alice", "password": "wrong"}, format="json").status_code, 400)
        r = self.client.post("/api/auth/register/",
            {"username": "carol", "email": "c@example.com", "password": "Pass@12345"}, format="json")
        self.assertEqual(r.status_code, 201); self.assertIn("token", r.data)

    def test_order_create_total_stock_and_isolation(self):
        self.assertEqual(self.client.get("/api/orders/").status_code, 401)
        self.auth()
        r = self.client.post("/api/orders/", {"product": self.phone.id, "quantity": 2}, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["total_price"], "20000.00")
        self.assertEqual(r.data["user"], "alice")
        self.phone.refresh_from_db(); self.assertEqual(self.phone.stock, 8)
        oid = r.data["id"]
        self.assertEqual(self.client.get(f"/api/orders/{oid}/").status_code, 200)
        other_token = Token.objects.create(user=self.other)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {other_token.key}")
        self.assertEqual(self.client.get("/api/orders/").data["count"], 0)
        self.assertEqual(self.client.get(f"/api/orders/{oid}/").status_code, 404)

    def test_order_validation_stock_and_quantity(self):
        self.auth()
        self.assertEqual(self.client.post("/api/orders/",
            {"product": self.buds.id, "quantity": 99}, format="json").status_code, 400)
        self.assertEqual(self.client.post("/api/orders/",
            {"product": self.buds.id, "quantity": 0}, format="json").status_code, 400)
        self.assertEqual(Order.objects.count(), 0)
        self.buds.refresh_from_db(); self.assertEqual(self.buds.stock, 5)

    def test_review_and_average_rating_bonus(self):
        self.auth()
        r = self.client.post("/api/reviews/", {"product": self.phone.id, "rating": 5,
            "comment": "Great"}, format="json")
        self.assertEqual(r.status_code, 201)
        detail = self.client.get(f"/api/products/{self.phone.id}/")
        self.assertEqual(detail.data["average_rating"], 5.0)
        self.assertEqual(detail.data["review_count"], 1)
        self.assertEqual(self.client.post("/api/reviews/",
            {"product": self.buds.id, "rating": 9}, format="json").status_code, 400)
