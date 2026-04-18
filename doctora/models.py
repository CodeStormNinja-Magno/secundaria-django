from django.db import models

class Historia(models.Model):
    apellidopaterno = models.CharField(max_length=100)
    apellidomaterno = models.CharField(max_length=100)
    nombres = models.CharField(max_length=100)
    edad = models.CharField(max_length=100)
    fechaylugardenacimiento = models.CharField(max_length=100)
    domicilio = models.CharField(max_length=100)
    telefono = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=100)
    habitoalimentacionvivienda = models.CharField(max_length=100)
    enfermedadespreviascirugiasalergias = models.CharField(max_length=100)
    descripciondelpadecimiento = models.CharField(max_length=100)
    peso = models.CharField(max_length=100)
    talla = models.CharField(max_length=100)
    ta = models.CharField(max_length=100)
    fc = models.CharField(max_length=100)
    observaciones = models.CharField(max_length=100)
    diagnostico = models.CharField(max_length=100)
   
def __str__(self):
    return f"{self.apellidopaterno} {self.apellidomaterno} {self.nombres}"



        