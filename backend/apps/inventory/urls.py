from django.urls import path
from .views import (
    BranchListCreateView, BranchDetailView,
    WarehouseListCreateView, WarehouseDetailView,
    StockListCreateView, StockDetailView,
    StockTransferListCreateView, StockTransferDetailView,
    StockAdjustmentListCreateView, StockAdjustmentDetailView
)

urlpatterns = [
    path('branches/', BranchListCreateView.as_view(), name='branch_list_create'),
    path('branches/<int:pk>/', BranchDetailView.as_view(), name='branch_detail'),
    path('warehouses/', WarehouseListCreateView.as_view(), name='warehouse_list_create'),
    path('warehouses/<int:pk>/', WarehouseDetailView.as_view(), name='warehouse_detail'),
    path('stocks/', StockListCreateView.as_view(), name='stock_list_create'),
    path('stocks/<int:pk>/', StockDetailView.as_view(), name='stock_detail'),
    path('transfers/', StockTransferListCreateView.as_view(), name='stock_transfer_list_create'),
    path('transfers/<int:pk>/', StockTransferDetailView.as_view(), name='stock_transfer_detail'),
    path('adjustments/', StockAdjustmentListCreateView.as_view(), name='stock_adjustment_list_create'),
    path('adjustments/<int:pk>/', StockAdjustmentDetailView.as_view(), name='stock_adjustment_detail'),
]
