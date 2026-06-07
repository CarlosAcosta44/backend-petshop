from rest_framework import viewsets, mixins
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Count, F
from django.utils import timezone
from datetime import timedelta

from .models import Sale, SaleItem
from .serializers import SaleSerializer
from apps.products.models import Product

class SaleViewSet(mixins.CreateModelMixin,
                  mixins.ListModelMixin,
                  mixins.RetrieveModelMixin,
                  viewsets.GenericViewSet):
    """
    ViewSet para registrar y consultar ventas.
    No permite modificar ni eliminar ventas por motivos de auditoría y consistencia de inventario.
    """
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated]
    ordering = ['-created_at']


class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Retorna estadísticas básicas para el dashboard principal:
        - Total de productos activos.
        - Ventas del mes actual.
        - Cantidad de productos con stock bajo.
        - Valor total del inventario (Costo y Precio de venta).
        """
        # 1. Total productos activos
        total_products = Product.objects.filter(is_active=True).count()

        # 2. Ventas del mes en curso
        now = timezone.now()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        sales_this_month = Sale.objects.filter(created_at__gte=start_of_month).aggregate(total=Sum('total'))['total'] or 0.00

        # 3. Productos con stock bajo
        low_stock_count = Product.objects.filter(stock__lte=F('min_stock'), is_active=True).count()

        # 4. Valor total del inventario
        inventory_cost_value = Product.objects.filter(is_active=True).aggregate(
            total=Sum(F('stock') * F('cost'))
        )['total'] or 0.00
        
        inventory_retail_value = Product.objects.filter(is_active=True).aggregate(
            total=Sum(F('stock') * F('price'))
        )['total'] or 0.00

        return Response({
            "total_products": total_products,
            "sales_this_month": float(sales_this_month),
            "low_stock_products": low_stock_count,
            "inventory_value": {
                "cost": float(inventory_cost_value),
                "retail": float(inventory_retail_value),
            }
        })


class SalesByMonthView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Retorna las ventas mensuales agregadas de los últimos 6 meses para gráficas.
        """
        from django.db.models.functions import TruncMonth
        
        six_months_ago = timezone.now() - timedelta(days=180)
        sales = Sale.objects.filter(created_at__gte=six_months_ago) \
                            .annotate(month=TruncMonth('created_at')) \
                            .values('month') \
                            .annotate(total_sales=Sum('total')) \
                            .order_by('month')

        data = []
        for s in sales:
            data.append({
                "month": s['month'].strftime('%Y-%m'),
                "total": float(s['total_sales'])
            })
        return Response(data)


class TopProductsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        Retorna los 5 productos más vendidos basados en la cantidad total de ítems.
        """
        top_items = SaleItem.objects.values('product__id', 'product__name', 'product__sku') \
                                    .annotate(quantity_sold=Sum('quantity'), total_revenue=Sum('subtotal')) \
                                    .order_by('-quantity_sold')[:5]
        
        return Response(top_items)
