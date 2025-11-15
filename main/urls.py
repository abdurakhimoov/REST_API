from django.urls import path
from . import views

urlpatterns = [
    path('category_list', views.list_category),
    path('category_detail/<int:id>/', views.detail_category),
    path('product_list', views.list_product),
    path('product_detail/<int:id>/', views.detail_product),
]