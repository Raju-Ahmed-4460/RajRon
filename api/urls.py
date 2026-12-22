from django.urls import path,include

urlpatterns = [
    path("users/",include("users.urls")),
    path("product/",include("product.product_urls")),
    path("category/",include("product.category_urls")),
]
