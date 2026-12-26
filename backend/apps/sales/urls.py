from django.urls import path
from .views import (
    CustomerListCreateView, CustomerDetailView,
    SaleListCreateView, SaleDetailView,
    PurchaseOrderListCreateView, PurchaseOrderDetailView,
    ReturnListCreateView, ReturnDetailView
)

urlpatterns = [
    path('customers/', CustomerListCreateView.as_view(), name='customer_list_create'),
    path('customers/<int:pk>/', CustomerDetailView.as_view(), name='customer_detail'),
    path('sales/', SaleListCreateView.as_view(), name='sale_list_create'),
    path('sales/<int:pk>/', SaleDetailView.as_view(), name='sale_detail'),
    path('purchase-orders/', PurchaseOrderListCreateView.as_view(), name='purchase_order_list_create'),
    path('purchase-orders/<int:pk>/', PurchaseOrderDetailView.as_view(), name='purchase_order_detail'),
    path('returns/', ReturnListCreateView.as_view(), name='return_list_create'),
    path('returns/<int:pk>/', ReturnDetailView.as_view(), name='return_detail'),
]
