from django.views.generic import ListView, DetailView
from .models import canciones

class CancionListView(ListView):
    model = canciones
    template_name = "flowmusic/lista.html"
    context_object_name = "canciones"
    paginate_by = 20
    ordering = ["artista", "álbum", "título"]

class CancionDetailView(DetailView):
    model = canciones
    template_name = "flowmusic/detalle.html"
    context_object_name = "cancion"