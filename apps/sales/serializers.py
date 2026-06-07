from rest_framework import serializers
from django.db import transaction
from .models import Sale, SaleItem
from apps.products.models import Product, StockMovement

class SaleItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    sku = serializers.CharField(source='product.sku', read_only=True)

    class Meta:
        model = SaleItem
        fields = ('id', 'product', 'product_name', 'sku', 'quantity', 'unit_price', 'subtotal')
        read_only_fields = ('id', 'subtotal')


class SaleSerializer(serializers.ModelSerializer):
    items = SaleItemSerializer(many=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = Sale
        fields = ('id', 'total', 'notes', 'created_by', 'created_by_username', 'items', 'created_at')
        read_only_fields = ('id', 'total', 'created_by', 'created_at')

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        request = self.context.get('request')
        user = request.user if request and request.user else None
        
        # Wrapped in atomic database transaction
        with transaction.atomic():
            # Create sale shell first
            sale = Sale.objects.create(created_by=user, total=0.00, **validated_data)
            total = 0.00

            for item_data in items_data:
                product = item_data['product']
                quantity = item_data['quantity']
                unit_price = item_data['unit_price']

                # Validation checks
                if quantity <= 0:
                    raise serializers.ValidationError(
                        {"items": f"La cantidad para el producto {product.name} debe ser mayor que cero."}
                    )

                if product.stock < quantity:
                    raise serializers.ValidationError(
                        {"items": f"Stock insuficiente para {product.name}. Stock actual: {product.stock}, solicitado: {quantity}"}
                    )

                # Create StockMovement. 
                # The StockMovement's custom save() automatically handles updating the product's stock!
                StockMovement.objects.create(
                    product=product,
                    type='output',
                    quantity=quantity,
                    reason=f"Venta #{sale.id}",
                    notes=f"Descuento automático por registro de venta.",
                    created_by=user
                )

                subtotal = unit_price * quantity
                total += subtotal
                
                SaleItem.objects.create(
                    sale=sale,
                    product=product,
                    quantity=quantity,
                    unit_price=unit_price,
                    subtotal=subtotal
                )

            # Update final total in database
            sale.total = total
            sale.save()

        return sale
