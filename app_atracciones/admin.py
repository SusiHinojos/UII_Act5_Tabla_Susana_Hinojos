from django.contrib import admin

# Register your models here.

from . models import Atracciones
# Registrar el modelo Atracciones en el admin
admin.site.register(Atracciones)