from django.db import models

class Supplier(models.Model):
    name = models.CharField(max_length=150, unique=True, verbose_name="Nombre de la Empresa")
    contact_name = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nombre de Contacto")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    email = models.EmailField(blank=True, null=True, verbose_name="Correo Electrónico")
    address = models.TextField(blank=True, null=True, verbose_name="Dirección")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")

    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"
        ordering = ['name']

    def __str__(self):
        return self.name
