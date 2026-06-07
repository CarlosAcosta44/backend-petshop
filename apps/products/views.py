from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from apps.users.permissions import IsAdminOrReadOnly
from .models import Product, StockMovement
from .serializers import ProductSerializer, StockMovementSerializer
from .filters import ProductFilter

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_class = ProductFilter
    search_fields = ['name', 'sku', 'description']
    ordering_fields = ['name', 'price', 'stock', 'created_at']
    ordering = ['name'] # default ordering

    @action(detail=False, methods=['get'], url_path='low-stock')
    def low_stock(self, request):
        """
        Retorna los productos que están con inventario menor o igual al stock mínimo.
        """
        from django.db.models import F
        low_stock_products = self.queryset.filter(stock__lte=F('min_stock'), is_active=True)
        
        # Apply pagination if configured
        page = self.paginate_queryset(low_stock_products)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
            
        serializer = self.get_serializer(low_stock_products, many=True)
        return Response(serializer.data)


from rest_framework import mixins
from rest_framework.permissions import IsAuthenticated

class StockMovementViewSet(mixins.CreateModelMixin,
                           mixins.ListModelMixin,
                           mixins.RetrieveModelMixin,
                           viewsets.GenericViewSet):
    """
    ViewSet para registrar y consultar movimientos de stock.
    No permite modificar (update) ni eliminar (delete) registros para mantener la integridad de la auditoría.
    """
    queryset = StockMovement.objects.all()
    serializer_class = StockMovementSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['product', 'type']
    search_fields = ['reason', 'notes', 'product__name']
    ordering = ['-created_at']
