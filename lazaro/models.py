# Create your models here.
from django.db import models

class Formulario(models.Model):
    numero = models.CharField(max_length=100)
    grupo = models.CharField(max_length=100)
    curp = models.CharField(max_length=20)
    sexo = models.CharField(max_length=100)
    alumno = models.CharField(max_length=100)
    year = models.CharField(max_length=100)
    mes = models.CharField(max_length=100)
    dia = models.CharField(max_length=100)
    fechadenacimiento = models.CharField(max_length=100)
    edad = models.CharField(max_length=100)
    fechacambiante = models.CharField(max_length=100)
    sexoyedad = models.CharField(max_length=100)
    calleynumero = models.CharField(max_length=100)
    colonia = models.CharField(max_length=100)
    padreotutor = models.CharField(max_length=100)
    telalumno = models.CharField(max_length=100)
    telpapa = models.CharField(max_length=100)
    telmama = models.CharField(max_length=100)
    emergencia = models.CharField(max_length=100)
    nombrecontacto = models.CharField(max_length=100)
    clavetecnologia = models.CharField(max_length=100)
    nombretecnologia = models.CharField(max_length=100)
    hermanos = models.CharField(max_length=100)
    estatus = models.CharField(max_length=100)
    numero = models.CharField(max_length=100)
    fechaalta = models.CharField(max_length=100)
    fechabaja = models.CharField(max_length=100)
    enfermedadescronicas = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.numero} {self.grupo} {self.curp} {self.sexo} {self.alumno} {self.year} {self.mes} {self.dia} {self.fechadenacimiento} {self.edad} {self.fechacambiante} {self.sexoyedad} {self.calleynumero} {self.colonia} {self.padreotutor} {self.telalumno} {self.telpapa} {self.telmama} {self.emergencia} {self.nombrecontacto} {self.clavetecnologia} {self.nombretecnologia} {self.hermanos} {self.estatus} {self.numero} {self.fechaalta} {self.fechabaja} {self.enfermedadescronicas}"


        
