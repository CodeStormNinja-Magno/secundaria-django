from django.db import models

class Futbol(models.Model):
    equipos = models.CharField(max_length=100)
    posicion = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.equipos} {self.posicion}"

class Basquetball(models.Model):
    equipos = models.CharField(max_length=100)
    posicion = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.equipos} {self.posicion}"
    
class Jugadores(models.Model):
    nombre = models.CharField(max_length=100)
    Futbol = models.ForeignKey(Futbol, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre