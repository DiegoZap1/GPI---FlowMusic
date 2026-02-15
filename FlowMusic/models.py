from django.db import models

class canciones(models.Model):
    título = models.CharField(max_length=200)
    artista = models.CharField(max_length=200)
    álbum = models.CharField(max_length=200)
    fecha_lanzamiento = models.DateField(null=True)
    duración = models.DecimalField(max_digits=10, decimal_places=2)
    audio_file = models.FileField(upload_to="tracks/", null=True, blank=True)

    def __str__(self):
        return f"{self.título} por {self.artista}"