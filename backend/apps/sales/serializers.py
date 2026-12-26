from rest_framework import serializers
from .models import Customer, Sale, SaleItem, PurchaseOrder, PurchaseOrderItem, Return


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'name', 'email', 'phone', 'address', 'city', 'country',
                  'tax_id', 'customer_type', 'notes', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class SaleItemSerializer(serializers.ModelSerializer):
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    cost_price = serializers.ReadOnlyField()
    
    class Meta:
        model = SaleItem
        fields = ['id', 'sale', 'product', 'product_sku', 'product_name',
                  'quantity', 'unit_price', 'discount', 'tax', 'subtotal', 'cost_price']
        read_only_fields = ['id', 'subtotal']


class SaleSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    branch_code = serializers.CharField(source='branch.code', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    salesperson_name = serializers.CharField(source='salesperson.username', read_only=True)
    items = SaleItemSerializer(many=True, read_only=True)
    profit = serializers.ReadOnlyField()
    
    class Meta:
        model = Sale
        fields = ['id', 'invoice_number', 'customer', 'customer_name', 'branch', 'branch_name',
                  'branch_code', 'warehouse', 'warehouse_name', 'sale_date', 'subtotal',
                  'discount', 'tax', 'total', 'payment_method', 'status', 'notes',
                  'salesperson', 'salesperson_name', 'items', 'profit', 'created_at', 'updated_at']
        read_only_fields = ['id', 'sale_date', 'created_at', 'updated_at']


class SaleCreateSerializer(serializers.ModelSerializer):
    items = SaleItemSerializer(many=True, write_only=True)
    
    class Meta:
        model = Sale
        fields = ['invoice_number', 'customer', 'branch', 'warehouse', 'payment_method',
                  'status', 'notes', 'items']
    
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        validated_data['salesperson'] = self.context['request'].user
        
        # Calculate totals
        subtotal = sum(item['unit_price'] * item['quantity'] for item in items_data)
        validated_data['subtotal'] = subtotal
        validated_data['total'] = subtotal - validated_data.get('discount', 0) + validated_data.get('tax', 0)
        
        sale = Sale.objects.create(**validated_data)
        
        for item_data in items_data:
            item_data['subtotal'] = item_data['unit_price'] * item_data['quantity']
            SaleItem.objects.create(sale=sale, **item_data)
        
        return sale


class PurchaseOrderItemSerializer(serializers.ModelSerializer):
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = PurchaseOrderItem
        fields = ['id', 'purchase_order', 'product', 'product_sku', 'product_name',
                  'quantity', 'unit_price', 'discount', 'subtotal', 'received_quantity']
        read_only_fields = ['id', 'subtotal']


class PurchaseOrderSerializer(serializers.ModelSerializer):
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    branch_code = serializers.CharField(source='branch.code', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.username', read_only=True)
    items = PurchaseOrderItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = PurchaseOrder
        fields = ['id', 'order_number', 'supplier', 'supplier_name', 'branch', 'branch_name',
                  'branch_code', 'warehouse', 'warehouse_name', 'order_date', 'expected_date',
                  'received_date', 'subtotal', 'discount', 'tax', 'shipping_cost', 'total',
                  'status', 'notes', 'created_by', 'created_by_name', 'approved_by',
                  'approved_by_name', 'items', 'created_at', 'updated_at']
        read_only_fields = ['id', 'order_date', 'created_at', 'updated_at']


class PurchaseOrderCreateSerializer(serializers.ModelSerializer):
    items = PurchaseOrderItemSerializer(many=True, write_only=True)
    
    class Meta:
        model = PurchaseOrder
        fields = ['order_number', 'supplier', 'branch', 'warehouse', 'expected_date',
                  'discount', 'tax', 'shipping_cost', 'status', 'notes', 'items']
    
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        validated_data['created_by'] = self.context['request'].user
        
        # Calculate totals
        subtotal = sum(item['unit_price'] * item['quantity'] for item in items_data)
        validated_data['subtotal'] = subtotal
        validated_data['total'] = subtotal - validated_data.get('discount', 0) + validated_data.get('tax', 0) + validated_data.get('shipping_cost', 0)
        
        purchase_order = PurchaseOrder.objects.create(**validated_data)
        
        for item_data in items_data:
            item_data['subtotal'] = item_data['unit_price'] * item_data['quantity']
            PurchaseOrderItem.objects.create(purchase_order=purchase_order, **item_data)
        
        return purchase_order


class ReturnSerializer(serializers.ModelSerializer):
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    sale_invoice = serializers.CharField(source='sale.invoice_number', read_only=True)
    purchase_order_number = serializers.CharField(source='purchase_order.order_number', read_only=True)
    processed_by_name = serializers.CharField(source='processed_by.username', read_only=True)
    
    class Meta:
        model = Return
        fields = ['id', 'return_number', 'return_type', 'sale', 'sale_invoice',
                  'purchase_order', 'purchase_order_number', 'product', 'product_sku',
                  'product_name', 'quantity', 'reason', 'status', 'refund_amount',
                  'notes', 'processed_by', 'processed_by_name', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
