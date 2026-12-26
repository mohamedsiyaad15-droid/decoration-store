from django.urls import path
from .views import (
    dashboard_stats, sales_over_time, top_products, recent_sales,
    low_stock_products, expense_summary, branch_performance
)

urlpatterns = [
    path('stats/', dashboard_stats, name='dashboard_stats'),
    path('sales-over-time/', sales_over_time, name='sales_over_time'),
    path('top-products/', top_products, name='top_products'),
    path('recent-sales/', recent_sales, name='recent_sales'),
    path('low-stock/', low_stock_products, name='low_stock_products'),
    path('expense-summary/', expense_summary, name='expense_summary'),
    path('branch-performance/', branch_performance, name='branch_performance'),
]
