from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SaleViewSet, DashboardStatsView, SalesByMonthView, TopProductsView

router = DefaultRouter()
router.register('', SaleViewSet, basename='sale')

urlpatterns = [
    path('reports/dashboard/', DashboardStatsView.as_view(), name='dashboard_stats'),
    path('reports/sales-by-month/', SalesByMonthView.as_view(), name='sales_by_month'),
    path('reports/top-products/', TopProductsView.as_view(), name='top_products'),
    path('', include(router.urls)),
]
