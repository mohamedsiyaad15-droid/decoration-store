from rest_framework import serializers
from .models import Branch, Warehouse, Stock, StockTransfer, StockAdjustment


class BranchSerializer(serializers.ModelSerializer):
    manager_name = serializers.CharField(source='manager.username', read_only=True)
    
    class Meta:
        model = Branch
        fields = ['id', 'name', 'code', 'address', 'city', 'country', 'phone', 'email',
                  'manager', 'manager_name', 'is_active', 'opened_date', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class WarehouseSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    branch_code = serializers.CharField(source='branch.code', read_only=True)
    manager_name = serializers.CharField(source='manager.username', read_only=True)
    
    class Meta:
        model = Warehouse
        fields = ['id', 'name', 'code', 'branch', 'branch_name', 'branch_code',
                  'address', 'capacity', 'manager', 'manager_name', 'is_active',
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class StockSerializer(serializers.ModelSerializer):
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    warehouse_code = serializers.CharField(source='warehouse.code', read_only=True)
    is_low_stock = serializers.ReadOnlyField()
    
    class Meta:
        model = Stock
        fields = ['id', 'product', 'product_sku', 'product_name', 
                  'warehouse', 'warehouse_name', 'warehouse_code',
                  'quantity', 'minimum_stock', 'is_low_stock', 'location',
                  'last_restocked', 'updated_at']
        read_only_fields = ['id', 'updated_at']


class StockTransferSerializer(serializers.ModelSerializer):
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    from_warehouse_name = serializers.CharField(source='from_warehouse.name', read_only=True)
    to_warehouse_name = serializers.CharField(source='to_warehouse.name', read_only=True)
    requested_by_name = serializers.CharField(source='requested_by.username', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.username', read_only=True)
    
    class Meta:
        model = StockTransfer
        fields = ['id', 'transfer_number', 'product', 'product_sku', 'product_name',
                  'from_warehouse', 'from_warehouse_name', 'to_warehouse', 'to_warehouse_name',
                  'quantity', 'status', 'notes', 'requested_by', 'requested_by_name',
                  'approved_by', 'approved_by_name', 'requested_at', 'approved_at', 'completed_at']
        read_only_fields = ['id', 'requested_at', 'approved_at', 'completed_at']


class StockAdjustmentSerializer(serializers.ModelSerializer):
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    performed_by_name = serializers.CharField(source='performed_by.username', read_only=True)
    
    class Meta:
        model = StockAdjustment
        fields = ['id', 'adjustment_number', 'product', 'product_sku', 'product_name',
                  'warehouse', 'warehouse_name', 'quantity', 'reason', 'notes',
                  'performed_by', 'performed_by_name', 'created_at']
        read_only_fields = ['id', 'created_at']
