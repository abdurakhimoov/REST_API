from django.urls import path
from . import views

urlpatterns = [
    path('category_list/', views.CategoryListView.as_view()),
    path('category_detail/<int:id>/', views.CategoryDetailView.as_view()),
    path('product_list', views.ProductListView.as_view()),
    path('product_detail/<int:id>/', views.ProductDetailView.as_view()),
]