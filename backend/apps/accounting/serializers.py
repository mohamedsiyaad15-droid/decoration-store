from rest_framework import serializers
from .models import Account, Transaction, TransactionLine, Expense, Revenue, Budget


class AccountSerializer(serializers.ModelSerializer):
    parent_name = serializers.CharField(source='parent.name', read_only=True)
    
    class Meta:
        model = Account
        fields = ['id', 'code', 'name', 'account_type', 'parent', 'parent_name', 
                  'description', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']


class TransactionLineSerializer(serializers.ModelSerializer):
    account_code = serializers.CharField(source='account.code', read_only=True)
    account_name = serializers.CharField(source='account.name', read_only=True)
    
    class Meta:
        model = TransactionLine
        fields = ['id', 'transaction', 'account', 'account_code', 'account_name',
                  'debit', 'credit', 'description']
        read_only_fields = ['id']


class TransactionSerializer(serializers.ModelSerializer):

    branch_name = serializers.CharField(source='branch.name', read_only=True)
    branch_code = serializers.CharField(source='branch.code', read_only=True)
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    posted_by_name = serializers.CharField(source='posted_by.username', read_only=True)
    lines = TransactionLineSerializer(many=True, read_only=True)
    
    class Meta:
        model = Transaction
        fields = ['id', 'transaction_number', 'transaction_type', 'transaction_date',
                  'reference', 'description', 'branch', 'branch_name', 'branch_code',
                  'status', 'total_debit', 'total_credit', 'created_by', 'created_by_name',
                  'posted_by', 'posted_by_name', 'posted_at', 'lines', 'created_at', 'updated_at']
        read_only_fields = ['id', 'transaction_date', 'created_at', 'updated_at']


class ExpenseSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    branch_code = serializers.CharField(source='branch.code', read_only=True)
    submitted_by_name = serializers.CharField(source='submitted_by.username', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.username', read_only=True)
    
    class Meta:
        model = Expense
        fields = ['id', 'expense_number', 'category', 'amount', 'expense_date', 'description',
                  'vendor', 'invoice_number', 'payment_method', 'branch', 'branch_name',
                  'branch_code', 'status', 'receipt', 'notes', 'submitted_by', 'submitted_by_name',
                  'approved_by', 'approved_by_name', 'approved_at', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'approved_at']


class RevenueSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    branch_code = serializers.CharField(source='branch.code', read_only=True)
    recorded_by_name = serializers.CharField(source='recorded_by.username', read_only=True)
    
    class Meta:
        model = Revenue
        fields = ['id', 'revenue_number', 'source', 'amount', 'revenue_date', 'description',
                  'branch', 'branch_name', 'branch_code', 'reference', 'notes',
                  'recorded_by', 'recorded_by_name', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class BudgetSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    branch_code = serializers.CharField(source='branch.code', read_only=True)
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Budget
        fields = ['id', 'budget_number', 'name', 'period', 'start_date', 'end_date',
                  'branch', 'branch_name', 'branch_code', 'total_budget', 'actual_spent',
                  'remaining', 'status', 'notes', 'created_by', 'created_by_name',
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
