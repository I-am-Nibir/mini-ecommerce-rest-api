from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, OrderViewSet, ProductViewSet, ReviewViewSet, register

router = DefaultRouter()
router.register("categories", CategoryViewSet)
router.register("products", ProductViewSet)
router.register("orders", OrderViewSet, basename="order")
router.register("reviews", ReviewViewSet)

urlpatterns = [
    path("auth/register/", register, name="register"),
    path("auth/login/", obtain_auth_token, name="login"),  # POST username+password -> {"token": ...}
] + router.urls
