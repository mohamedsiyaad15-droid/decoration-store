from django.urls import path
from .views import (
    AccountListCreateView, AccountDetailView,
    TransactionListCreateView, TransactionDetailView, TransactionLineListView,
    ExpenseListCreateView, ExpenseDetailView,
    RevenueListCreateView, RevenueDetailView,
    BudgetListCreateView, BudgetDetailView
)

urlpatterns = [
    path('accounts/', AccountListCreateView.as_view(), name='account_list_create'),
    path('accounts/<int:pk>/', AccountDetailView.as_view(), name='account_detail'),
    path('transactions/', TransactionListCreateView.as_view(), name='transaction_list_create'),
    path('transactions/<int:pk>/', TransactionDetailView.as_view(), name='transaction_detail'),
    path('transaction-lines/', TransactionLineListView.as_view(), name='transaction_line_list'),
    path('expenses/', ExpenseListCreateView.as_view(), name='expense_list_create'),
    path('expenses/<int:pk>/', ExpenseDetailView.as_view(), name='expense_detail'),
    path('revenues/', RevenueListCreateView.as_view(), name='revenue_list_create'),
    path('revenues/<int:pk>/', RevenueDetailView.as_view(), name='revenue_detail'),
    path('budgets/', BudgetListCreateView.as_view(), name='budget_list_create'),
    path('budgets/<int:pk>/', BudgetDetailView.as_view(), name='budget_detail'),
]
