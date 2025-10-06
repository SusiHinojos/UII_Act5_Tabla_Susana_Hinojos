from django.db import models

# Create your models here.
class Atracciones(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.PositiveIntegerField()
    estado = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} {self.capacidad}"