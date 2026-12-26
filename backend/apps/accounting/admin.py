from django.contrib import admin
from .models import Account, Transaction, TransactionLine, Expense, Revenue, Budget


class TransactionLineInline(admin.TabularInline):
    model = TransactionLine
    extra = 0


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'account_type', 'parent', 'is_active']
    list_filter = ['account_type', 'is_active']
    search_fields = ['code', 'name']


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['transaction_number', 'transaction_type', 'transaction_date', 'total_debit', 'total_credit', 'status']
    list_filter = ['transaction_type', 'status', 'branch']
    search_fields = ['transaction_number', 'reference']
    readonly_fields = ['transaction_date', 'created_at', 'updated_at']
    inlines = [TransactionLineInline]


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['expense_number', 'category', 'amount', 'expense_date', 'branch', 'status']
    list_filter = ['category', 'status', 'branch']
    search_fields = ['expense_number', 'vendor', 'invoice_number']
    readonly_fields = ['created_at', 'updated_at', 'approved_at']


@admin.register(Revenue)
class RevenueAdmin(admin.ModelAdmin):
    list_display = ['revenue_number', 'source', 'amount', 'revenue_date', 'branch']
    list_filter = ['source', 'branch']
    search_fields = ['revenue_number', 'reference']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ['budget_number', 'name', 'period', 'start_date', 'end_date', 'total_budget', 'actual_spent', 'remaining', 'status']
    list_filter = ['period', 'status', 'branch']
    search_fields = ['budget_number', 'name']
    readonly_fields = ['created_at', 'updated_at']
