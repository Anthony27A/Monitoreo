from django.db import models

class Especie(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    sensibilidad_contaminacion = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Arbol(models.Model):
    id = models.AutoField(primary_key=True)
    especie = models.ForeignKey(Especie, on_delete=models.CASCADE)
    ubicacion_gps = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.especie.nombre}"


class Muestra(models.Model):
    id = models.AutoField(primary_key=True)
    liquen_id = models.IntegerField()
    arbol = models.ForeignKey(Arbol, on_delete=models.CASCADE)
    cobertura = models.DecimalField(max_digits=5, decimal_places=2)  # porcentaje

    def __str__(self):
        return f"Muestra {self.id} - Árbol {self.arbol.id}"


class CalidadAire(models.Model):
    id = models.AutoField(primary_key=True)
    muestra = models.ForeignKey(Muestra, on_delete=models.CASCADE)
    nivel_polucion = models.CharField(max_length=100)

    def __str__(self):
        return f"Calidad Aire {self.id} - Nivel {self.nivel_polucion}"


class Estudio(models.Model):
    id = models.AutoField(primary_key=True)
    zona_urbana = models.CharField(max_length=100)
    fecha = models.DateField()
    tendencia = models.CharField(max_length=100)

    def __str__(self):
        return f"Estudio {self.id} - {self.zona_urbana} ({self.fecha})"
