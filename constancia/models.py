from django.db import models
from salon.models import Alumno
from boletas.models import Boleta

class Constancia(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    boleta = models.ForeignKey(Boleta, on_delete=models.CASCADE)
    archivo = models.FileField(upload_to='constancia/')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.alumno} {self.fecha_subida}"