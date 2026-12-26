from rest_framework import serializers
from .models import Category, Brand, Supplier, Product


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'main_category', 'description', 'image', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ['id', 'name', 'country', 'website', 'logo', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = ['id', 'name', 'contact_person', 'email', 'phone', 'address', 'city',
                  'country', 'tax_id', 'payment_terms', 'notes', 'is_active', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    brand_name = serializers.CharField(source='brand.name', read_only=True)
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)
    final_price = serializers.ReadOnlyField()
    profit_margin = serializers.ReadOnlyField()
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'sku', 'barcode', 'name', 'category', 'category_name', 
                  'brand', 'brand_name', 'supplier', 'supplier_name',
                  'purchase_price', 'selling_price', 'discount', 'tax',
                  'material', 'color', 'size', 'weight', 'capacity', 'dimensions',
                  'description', 'warranty', 'country_of_origin',
                  'image1', 'image2', 'image3', 'image4',
                  'status', 'final_price', 'profit_margin',
                  'created_at', 'updated_at', 'created_by', 'created_by_name']
        read_only_fields = ['id', 'created_at', 'updated_at', 'created_by']


class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['sku', 'barcode', 'name', 'category', 'brand', 'supplier',
                  'purchase_price', 'selling_price', 'discount', 'tax',
                  'material', 'color', 'size', 'weight', 'capacity', 'dimensions',
                  'description', 'warranty', 'country_of_origin',
                  'image1', 'image2', 'image3', 'image4', 'status']
    
    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


class ProductUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['sku', 'barcode', 'name', 'category', 'brand', 'supplier',
                  'purchase_price', 'selling_price', 'discount', 'tax',
                  'material', 'color', 'size', 'weight', 'capacity', 'dimensions',
                  'description', 'warranty', 'country_of_origin',
                  'image1', 'image2', 'image3', 'image4', 'status']
