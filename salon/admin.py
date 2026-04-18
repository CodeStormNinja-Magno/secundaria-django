from django.contrib import admin
from .models import Alumno # Importamos modelo
from .models import Profesor
from .models import Materia
# Opcion simple
admin.site.register(Alumno)
admin.site.register(Profesor)
admin.site.register(Materia)