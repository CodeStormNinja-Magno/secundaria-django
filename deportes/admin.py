from django.contrib import admin
from .models import Futbol # Importamos modelo
from .models import Basquetball
from .models import Jugadores

# Opcion simple
admin.site.register(Futbol)
admin.site.register(Basquetball)
admin.site.register(Jugadores)