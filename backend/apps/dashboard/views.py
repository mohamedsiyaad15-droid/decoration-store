from rest_framework import generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Sum, Count, Avg, F, DecimalField, Case, When
from django.db.models.functions import TruncDate, TruncMonth, TruncYear
from django.utils import timezone
from datetime import datetime, timedelta

from apps.sales.models import Sale, SaleItem, Customer
from apps.products.models import Product
from apps.inventory.models import Stock, Branch
from apps.accounting.models import Expense, Revenue
from apps.users.models import User


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def dashboard_stats(request):
    """Get overall dashboard statistics"""
    
    # Date ranges
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    year_ago = today - timedelta(days=365)
    
    # Sales statistics
    total_sales = Sale.objects.filter(status='completed').count()
    total_revenue = Sale.objects.filter(status='completed').aggregate(
        total=Sum('total')
    )['total'] or 0
    
    today_sales = Sale.objects.filter(
        status='completed',
        sale_date__date=today
    ).aggregate(total=Sum('total'))['total'] or 0
    
    week_sales = Sale.objects.filter(
        status='completed',
        sale_date__date__gte=week_ago
    ).aggregate(total=Sum('total'))['total'] or 0
    
    month_sales = Sale.objects.filter(
        status='completed',
        sale_date__date__gte=month_ago
    ).aggregate(total=Sum('total'))['total'] or 0
    
    year_sales = Sale.objects.filter(
        status='completed',
        sale_date__date__gte=year_ago
    ).aggregate(total=Sum('total'))['total'] or 0
    
    # Profit calculation
    total_profit = sum(sale.profit for sale in Sale.objects.filter(status='completed'))
    
    # Inventory statistics
    total_products = Product.objects.filter(status='active').count()
    low_stock_count = Stock.objects.filter(is_low_stock=True).count()
    total_stock_value = sum(
        stock.quantity * stock.product.purchase_price 
        for stock in Stock.objects.all()
    )
    
    # Customer statistics
    total_customers = Customer.objects.filter(is_active=True).count()
    new_customers_month = Customer.objects.filter(
        created_at__date__gte=month_ago
    ).count()
    
    # Employee statistics
    total_employees = User.objects.filter(is_active=True).count()
    
    # Expense statistics
    total_expenses = Expense.objects.filter(status='paid').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    month_expenses = Expense.objects.filter(
        status='paid',
        expense_date__gte=month_ago
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    return Response({
        'sales': {
            'total_count': total_sales,
            'total_revenue': total_revenue,
            'today': today_sales,
            'week': week_sales,
            'month': month_sales,
            'year': year_sales,
            'total_profit': total_profit,
        },
        'inventory': {
            'total_products': total_products,
            'low_stock_count': low_stock_count,
            'total_stock_value': total_stock_value,
        },
        'customers': {
            'total': total_customers,
            'new_this_month': new_customers_month,
        },
        'employees': {
            'total': total_employees,
        },
        'expenses': {
            'total': total_expenses,
            'this_month': month_expenses,
        },
    })


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def sales_over_time(request):
    """Get sales data over time for charts"""
    period = request.query_params.get('period', 'daily')
    
    if period == 'daily':
        sales = Sale.objects.filter(status='completed').annotate(
            date=TruncDate('sale_date')
        ).values('date').annotate(
            total=Sum('total'),
            count=Count('id')
        ).order_by('date')[:30]
    elif period == 'monthly':
        sales = Sale.objects.filter(status='completed').annotate(
            month=TruncMonth('sale_date')
        ).values('month').annotate(
            total=Sum('total'),
            count=Count('id')
        ).order_by('month')[:12]
    else:  # yearly
        sales = Sale.objects.filter(status='completed').annotate(
            year=TruncYear('sale_date')
        ).values('year').annotate(
            total=Sum('total'),
            count=Count('id')
        ).order_by('year')[:5]
    
    return Response(list(sales))


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def top_products(request):
    """Get best-selling products"""
    limit = int(request.query_params.get('limit', 10))
    
    top_products = SaleItem.objects.values(
        'product__sku',
        'product__name',
        'product__category__name'
    ).annotate(
        total_quantity=Sum('quantity'),
        total_revenue=Sum(F('quantity') * F('unit_price'))
    ).order_by('-total_quantity')[:limit]
    
    return Response(list(top_products))


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def recent_sales(request):
    """Get recent sales"""
    limit = int(request.query_params.get('limit', 10))
    
    sales = Sale.objects.filter(status='completed').select_related(
        'customer', 'branch', 'salesperson'
    ).order_by('-sale_date')[:limit]
    
    data = [{
        'invoice_number': sale.invoice_number,
        'customer': sale.customer.name if sale.customer else 'Walk-in',
        'total': float(sale.total),
        'sale_date': sale.sale_date,
        'branch': sale.branch.name,
        'salesperson': sale.salesperson.username if sale.salesperson else '',
    } for sale in sales]
    
    return Response(data)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def low_stock_products(request):
    """Get products with low stock"""
    limit = int(request.query_params.get('limit', 20))
    
    low_stock = Stock.objects.filter(is_low_stock=True).select_related(
        'product', 'warehouse'
    ).order_by('quantity')[:limit]
    
    data = [{
        'product_sku': stock.product.sku,
        'product_name': stock.product.name,
        'quantity': stock.quantity,
        'minimum_stock': stock.minimum_stock,
        'warehouse': stock.warehouse.name,
        'location': stock.location,
    } for stock in low_stock]
    
    return Response(data)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def expense_summary(request):
    """Get expense summary by category"""
    expenses = Expense.objects.filter(status='paid').values('category').annotate(
        total=Sum('amount')
    ).order_by('-total')
    
    return Response(list(expenses))


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def branch_performance(request):
    """Get performance by branch"""
    branches = Branch.objects.annotate(
        total_sales=Sum(
            Case(
                When(sales__status='completed', then=F('sales__total')),
                default=0,
                output_field=DecimalField()
            )
        ),
        sale_count=Count(
            Case(
                When(sales__status='completed', then=1),
            )
        )
    ).order_by('-total_sales')
    
    data = [{
        'branch_code': branch.code,
        'branch_name': branch.name,
        'total_sales': float(branch.total_sales or 0),
        'sale_count': branch.sale_count,
    } for branch in branches]
    
    return Response(data)
