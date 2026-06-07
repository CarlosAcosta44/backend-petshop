from django.db import models
from django.conf import settings
from apps.products.models import Product

class Sale(models.Model):
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Total")
    notes = models.TextField(blank=True, null=True, verbose_name="Notas/Comentarios")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        verbose_name="Vendido Por"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Venta")

    class Meta:
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"
        ordering = ['-created_at']

    def __str__(self):
        return f"Venta #{self.id} - Total: ${self.total} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"


class SaleItem(models.Model):
    sale = models.ForeignKey(
        Sale, 
        on_delete=models.CASCADE, 
        related_name="items", 
        verbose_name="Venta"
    )
    product = models.ForeignKey(
        Product, 
        on_delete=models.PROTECT, 
        related_name="sale_items", 
        verbose_name="Producto"
    )
    quantity = models.IntegerField(verbose_name="Cantidad")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio Unitario")
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Subtotal")

    class Meta:
        verbose_name = "Detalle de Venta"
        verbose_name_plural = "Detalles de Venta"

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    def save(self, *args, **kwargs):
        # Automatically calculate subtotal before saving
        self.subtotal = self.unit_price * self.quantity
        super().save(*args, **kwargs)
