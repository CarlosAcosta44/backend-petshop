import django_filters
from django.db.models import F
from .models import Product

class ProductFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name="price", lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name="price", lookup_expr='lte')
    low_stock = django_filters.BooleanFilter(method='filter_low_stock')

    class Meta:
        model = Product
        fields = ['category', 'supplier', 'is_active', 'sku']

    def filter_low_stock(self, queryset, name, value):
        if value:
            # Filters products where current stock is less than or equal to minimum stock limit
            return queryset.filter(stock__lte=F('min_stock'))
        return queryset
