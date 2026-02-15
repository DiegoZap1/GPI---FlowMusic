from django.contrib import admin
from .models import canciones

@admin.register(canciones)
class CancionesAdmin(admin.ModelAdmin):
    list_display = ("título", "artista", "álbum", "fecha_lanzamiento", "duración")
    search_fields = ("título", "artista", "álbum")