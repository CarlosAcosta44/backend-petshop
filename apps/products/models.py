from django.db import models
from django.conf import settings
from apps.categories.models import Category
from apps.suppliers.models import Supplier

class Product(models.Model):
    name = models.CharField(max_length=150, verbose_name="Nombre")
    description = models.TextField(blank=True, null=True, verbose_name="Descripción")
    sku = models.CharField(max_length=50, unique=True, verbose_name="SKU / Código Único")
    category = models.ForeignKey(
        Category, 
        on_delete=models.PROTECT, 
        related_name="products", 
        verbose_name="Categoría"
    )
    supplier = models.ForeignKey(
        Supplier, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="products", 
        verbose_name="Proveedor"
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio de Venta")
    cost = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Costo de Compra")
    stock = models.IntegerField(default=0, verbose_name="Cantidad en Stock")
    min_stock = models.IntegerField(default=5, verbose_name="Stock Mínimo (Alerta)")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Imagen")
    is_active = models.BooleanField(default=True, verbose_name="Activo")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Última Actualización")

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.sku})"

    @property
    def is_low_stock(self):
        return self.stock <= self.min_stock


class StockMovement(models.Model):
    MOVEMENT_TYPES = (
        ('input', 'Entrada'),
        ('output', 'Salida'),
        ('adjustment', 'Ajuste'),
    )

    product = models.ForeignKey(
        Product, 
        on_delete=models.CASCADE, 
        related_name="movements", 
        verbose_name="Producto"
    )
    type = models.CharField(max_length=15, choices=MOVEMENT_TYPES, verbose_name="Tipo de Movimiento")
    quantity = models.IntegerField(verbose_name="Cantidad")
    reason = models.CharField(max_length=100, blank=True, null=True, verbose_name="Motivo")
    notes = models.TextField(blank=True, null=True, verbose_name="Notas")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        verbose_name="Registrado Por"
    )

    class Meta:
        verbose_name = "Movimiento de Stock"
        verbose_name_plural = "Movimientos de Stock"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.get_type_display()} - {self.product.name} ({self.quantity})"

    def save(self, *args, **kwargs):
        from django.db import transaction
        is_new = self.pk is None
        with transaction.atomic():
            if is_new:
                product = self.product
                if self.type == 'input':
                    product.stock += self.quantity
                elif self.type == 'output':
                    product.stock -= self.quantity
                elif self.type == 'adjustment':
                    product.stock = self.quantity
                product.save()
            super().save(*args, **kwargs)
