from django.db import models

class Boleta(models.Model):
    alumno = models.CharField(max_length=100)
    archivo = models.FileField(upload_to='boleta/')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.alumno} {self.fecha_subida}"