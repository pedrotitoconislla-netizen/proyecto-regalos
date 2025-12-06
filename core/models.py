from django.db import models

class RegistroNino(models.Model):
    GENERO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
    ]

    nombre_nino = models.CharField(max_length=100, verbose_name="Nombre del niño/a")
    edad = models.PositiveSmallIntegerField(verbose_name="Edad")
    genero = models.CharField(max_length=1, choices=GENERO_CHOICES, verbose_name="Género")
    nombre_apoderado = models.CharField(max_length=100, verbose_name="Nombre del Apoderado")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre_nino} - {self.nombre_apoderado}"