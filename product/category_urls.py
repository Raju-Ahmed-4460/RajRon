from django.urls import path,include
from product import views

urlpatterns=[
    path("",views.category_view,name="allcategory_list"),
    path("<int:pk>/",views.single_category_view,name="singlecategory_list"),
]






