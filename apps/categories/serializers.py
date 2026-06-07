from rest_framework import serializers
from .models import Category

class CategorySerializer(serializers.ModelSerializer):
    # Dynamic field to fetch count of products belonging to this category
    products_count = serializers.IntegerField(source='products.count', read_only=True)

    class Meta:
        model = Category
        fields = ('id', 'name', 'description', 'icon', 'created_at', 'products_count')
        read_only_fields = ('id', 'created_at', 'products_count')
