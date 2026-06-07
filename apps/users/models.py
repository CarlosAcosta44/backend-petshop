from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Administrador'),
        ('employee', 'Empleado'),
    )
    email = models.EmailField(unique=True, verbose_name="Correo Electrónico")
    role = models.CharField(
        max_length=10, 
        choices=ROLE_CHOICES, 
        default='employee',
        verbose_name="Rol"
    )

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"
