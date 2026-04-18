from django.contrib import admin
from .models import Historia
from recetas.models import Receta


class RecetaInline(admin.TabularInline):
    model = Receta
    extra = 1


@admin.register(Historia)
class HistoriaAdmin(admin.ModelAdmin):
    list_display = (
        'apellidopaterno',
        'apellidomaterno',
        'nombres',
        'edad',
        'telefono',
        'diagnostico',
    )

    search_fields = (
        'apellidopaterno',
        'apellidomaterno',
        'nombres',
    )

    inlines = [RecetaInline]