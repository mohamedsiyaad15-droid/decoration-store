from django.urls import path
from .views import (
    CategoryListCreateView, CategoryDetailView,
    BrandListCreateView, BrandDetailView,
    SupplierListCreateView, SupplierDetailView,
    ProductListCreateView, ProductDetailView
)

urlpatterns = [
    path('categories/', CategoryListCreateView.as_view(), name='category_list_create'),
    path('categories/<int:pk>/', CategoryDetailView.as_view(), name='category_detail'),
    path('brands/', BrandListCreateView.as_view(), name='brand_list_create'),
    path('brands/<int:pk>/', BrandDetailView.as_view(), name='brand_detail'),
    path('suppliers/', SupplierListCreateView.as_view(), name='supplier_list_create'),
    path('suppliers/<int:pk>/', SupplierDetailView.as_view(), name='supplier_detail'),
    path('', ProductListCreateView.as_view(), name='product_list_create'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
]
