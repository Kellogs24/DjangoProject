from django.db import models

class Producto(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    publicado = models.BooleanField(default=True)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo