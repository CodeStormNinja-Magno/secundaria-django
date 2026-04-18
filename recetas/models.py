from django.db import models
from doctora.models import Historia

class Receta(models.Model):
    historia = models.ForeignKey(
        Historia,
        on_delete=models.CASCADE,
        related_name='recetas'
    )
    fecha = models.DateField(auto_now_add=True)
    medicamento = models.CharField(max_length=100)
    dosis = models.CharField(max_length=100)
    frecuencia = models.CharField(max_length=100)
    duracion = models.CharField(max_length=100)
    indicaciones = models.TextField()

    def __str__(self):
        return f"{self.medicamento} - {self.historia.nombres} {self.historia.apellidopaterno}"