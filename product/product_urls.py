from django.urls import path,include
from product import views

urlpatterns=[
    path("",views.product_view,name="allproduct_list"),
    path("<int:pk>/",views.single_product_view,name="singleproduct_list"),
]