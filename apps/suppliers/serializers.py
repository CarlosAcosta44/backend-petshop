from rest_framework import serializers
from .models import Supplier

class SupplierSerializer(serializers.ModelSerializer):
    products_count = serializers.IntegerField(source='products.count', read_only=True)

    class Meta:
        model = Supplier
        fields = ('id', 'name', 'contact_name', 'phone', 'email', 'address', 'created_at', 'products_count')
        read_only_fields = ('id', 'created_at', 'products_count')
