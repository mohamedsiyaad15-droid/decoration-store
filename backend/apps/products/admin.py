from django.contrib import admin
from .models import Category, Brand, Supplier, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'main_category', 'created_at']
    list_filter = ['main_category']
    search_fields = ['name', 'description']


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'website']
    search_fields = ['name', 'country']


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact_person', 'email', 'phone', 'city', 'is_active']
    list_filter = ['is_active', 'country']
    search_fields = ['name', 'contact_person', 'email']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['sku', 'name', 'category', 'brand', 'selling_price', 'status', 'created_at']
    list_filter = ['status', 'category', 'brand', 'created_at']
    search_fields = ['sku', 'barcode', 'name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('sku', 'barcode', 'name', 'category', 'brand', 'supplier', 'status')
        }),
        ('Pricing', {
            'fields': ('purchase_price', 'selling_price', 'discount', 'tax')
        }),
        ('Product Attributes', {
            'fields': ('material', 'color', 'size', 'weight', 'capacity', 'dimensions')
        }),
        ('Details', {
            'fields': ('description', 'warranty', 'country_of_origin')
        }),
        ('Images', {
            'fields': ('image1', 'image2', 'image3', 'image4')
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at')
        }),
    )
