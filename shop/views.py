from django.db import transaction
from django.db.models import Q
from rest_framework import filters, permissions, status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Category, Order, Product, Review
from .serializers import (CategorySerializer, OrderSerializer, ProductSerializer,
                          RegisterSerializer, ReviewSerializer)


@api_view(["GET"])
@permission_classes([permissions.AllowAny])
def api_root(request):
    return Response({
        "message": "Mini E-commerce REST API",
        "categories": "/api/categories/", "products": "/api/products/",
        "orders": "/api/orders/", "reviews": "/api/reviews/",
        "register": "/api/auth/register/", "login": "/api/auth/login/",
        "examples": ["/products/?search=phone", "/products/?category=1",
                     "/products/?ordering=price", "/products/?min_price=100&max_price=500"],
    })


@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    token, _ = Token.objects.get_or_create(user=user)
    return Response({"id": user.id, "username": user.username, "token": token.key},
                    status=status.HTTP_201_CREATED)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name"]
    ordering_fields = ["name", "created_at"]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("category").prefetch_related("reviews")
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "description"]          # ?search=phone
    ordering_fields = ["price", "stock", "created_at", "name"]  # ?ordering=price / -price

    def get_queryset(self):
        qs = super().get_queryset()
        params = self.request.query_params
        category = params.get("category")              # ?category=1 (id or name)
        if category:
            qs = qs.filter(Q(category_id=category) if category.isdigit()
                           else Q(category__name__iexact=category))
        if params.get("min_price"):
            qs = qs.filter(price__gte=params["min_price"])
        if params.get("max_price"):
            qs = qs.filter(price__lte=params["max_price"])
        if params.get("price"):                        # exact price filter
            qs = qs.filter(price=params["price"])
        if params.get("in_stock") in ("true", "1"):
            qs = qs.filter(stock__gt=0)
        return qs


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        # Users only ever see their own orders.
        return Order.objects.filter(user=self.request.user).select_related("product", "user")

    def perform_create(self, serializer):
        with transaction.atomic():
            product = Product.objects.select_for_update().get(pk=serializer.validated_data["product"].pk)
            quantity = serializer.validated_data["quantity"]
            product.stock -= quantity
            product.save(update_fields=["stock"])
            serializer.save(user=self.request.user, total_price=product.price * quantity)


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related("product", "user")
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    http_method_names = ["get", "post", "delete", "head", "options"]

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.query_params.get("product"):
            qs = qs.filter(product_id=self.request.query_params["product"])
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
