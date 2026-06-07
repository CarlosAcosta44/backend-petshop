from rest_framework import serializers
from .models import Product, StockMovement
from apps.categories.serializers import CategorySerializer
from apps.suppliers.serializers import SupplierSerializer
from apps.categories.models import Category
from apps.suppliers.models import Supplier

class ProductSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    category_detail = CategorySerializer(source='category', read_only=True)
    
    supplier = serializers.PrimaryKeyRelatedField(
        queryset=Supplier.objects.all(), 
        required=False, 
        allow_null=True
    )
    supplier_detail = SupplierSerializer(source='supplier', read_only=True)
    
    is_low_stock = serializers.ReadOnlyField()

    class Meta:
        model = Product
        fields = (
            'id', 'name', 'description', 'sku', 'category', 'category_detail',
            'supplier', 'supplier_detail', 'price', 'cost', 'stock', 'min_stock',
            'image', 'is_active', 'is_low_stock', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'is_low_stock', 'created_at', 'updated_at')


class StockMovementSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = StockMovement
        fields = (
            'id', 'product', 'product_name', 'type', 'quantity', 
            'reason', 'notes', 'created_at', 'created_by', 'created_by_username'
        )
        read_only_fields = ('id', 'created_at', 'created_by')

    def validate(self, attrs):
        product = attrs.get('product')
        movement_type = attrs.get('type')
        quantity = attrs.get('quantity')

        if quantity <= 0:
            raise serializers.ValidationError({"quantity": "La cantidad debe ser mayor a cero."})

        if movement_type == 'output' and product.stock < quantity:
            raise serializers.ValidationError({
                "quantity": f"Stock insuficiente. Stock actual: {product.stock}, cantidad solicitada: {quantity}."
            })

        return attrs

    def create(self, validated_data):
        # Assign current authenticated user
        request = self.context.get('request')
        if request and request.user:
            validated_data['created_by'] = request.user
        return super().create(validated_data)
