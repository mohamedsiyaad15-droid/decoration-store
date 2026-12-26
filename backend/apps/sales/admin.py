from django.contrib import admin
from .models import Customer, Sale, SaleItem, PurchaseOrder, PurchaseOrderItem, Return


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 0
    readonly_fields = ['subtotal']


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'customer_type', 'is_active', 'created_at']
    list_filter = ['customer_type', 'is_active']
    search_fields = ['name', 'email', 'phone']


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'customer', 'branch', 'sale_date', 'total', 'payment_method', 'status']
    list_filter = ['status', 'payment_method', 'branch', 'sale_date']
    search_fields = ['invoice_number', 'customer__name']
    readonly_fields = ['sale_date', 'created_at', 'updated_at']
    inlines = [SaleItemInline]


@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'supplier', 'branch', 'order_date', 'total', 'status']
    list_filter = ['status', 'branch', 'supplier']
    search_fields = ['order_number', 'supplier__name']
    readonly_fields = ['order_date', 'created_at', 'updated_at']


@admin.register(Return)
class ReturnAdmin(admin.ModelAdmin):
    list_display = ['return_number', 'return_type', 'product', 'quantity', 'status', 'created_at']
    list_filter = ['return_type', 'status']
    search_fields = ['return_number', 'product__name']
    readonly_fields = ['created_at', 'updated_at']
