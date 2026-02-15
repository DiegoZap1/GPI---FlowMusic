from django.urls import path
from .views import CancionListView, CancionDetailView

urlpatterns = [
    path("", CancionListView.as_view(), name="canciones_lista"),
    path("cancion/<int:pk>/", CancionDetailView.as_view(), name="cancion_detalle"),
]