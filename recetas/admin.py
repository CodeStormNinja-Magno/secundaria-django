from django.contrib import admin
from .models import Receta

@admin.register(Receta)
class RecetaAdmin(admin.ModelAdmin):
    list_display = ('medicamento', 'fecha', 'historia')
    search_fields = ('medicamento', 'historia__nombres', 'historia__apellidopaterno')
    list_filter = ('fecha',)