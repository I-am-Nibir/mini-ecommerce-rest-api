from django.contrib import admin
from django.urls import include, path
from shop.views import api_root

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", api_root, name="api-root"),
    path("api/", include("shop.urls")),
    # Aliases matching the assignment examples: /products/?search=phone etc.
    path("", include("shop.urls")),
]
