from django.contrib import admin
from .models import Branch, Warehouse, Stock, StockTransfer, StockAdjustment


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'city', 'manager_username', 'is_active', 'opened_date']
    list_filter = ['is_active', 'country']
    search_fields = ['name', 'code', 'city']


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'branch', 'manager_username', 'capacity', 'is_active']
    list_filter = ['is_active', 'branch']
    search_fields = ['name', 'code']


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ['product', 'warehouse', 'quantity', 'minimum_stock', 'is_low_stock', 'location']
    list_filter = ['warehouse']
    search_fields = ['product__sku', 'product__name', 'warehouse__name']
    readonly_fields = ['updated_at']


@admin.register(StockTransfer)
class StockTransferAdmin(admin.ModelAdmin):
    list_display = ['transfer_number', 'product', 'from_warehouse', 'to_warehouse', 
                    'quantity', 'status', 'requested_at']
    list_filter = ['status', 'from_warehouse', 'to_warehouse']
    search_fields = ['transfer_number', 'product__sku', 'product__name']
    readonly_fields = ['requested_at', 'approved_at', 'completed_at']


@admin.register(StockAdjustment)
class StockAdjustmentAdmin(admin.ModelAdmin):
    list_display = ['adjustment_number', 'product', 'warehouse', 'quantity', 'reason', 'created_at']
    list_filter = ['reason', 'warehouse']
    search_fields = ['adjustment_number', 'product__sku', 'product__name']
    readonly_fields = ['created_at']
