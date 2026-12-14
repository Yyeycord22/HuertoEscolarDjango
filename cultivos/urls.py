from django.urls import path
from .views import (
    CerrarSesionView,
    CultivoCreateView,
    CultivoDeleteView,
    CultivoListView,
    CultivoUpdateView,
    IniciarSesionView,
    PanelView,
    registro,
)

app_name = "cultivos"
urlpatterns = [
    path("", PanelView.as_view(), name="dashboard"),
    path("cuenta/registro/", registro, name="registro"),
    path("cuenta/ingresar/", IniciarSesionView.as_view(), name="login"),
    path("cuenta/salir/", CerrarSesionView.as_view(), name="logout"),
    path("cultivos/", CultivoListView.as_view(), name="list"),
    path("cultivos/nuevo/", CultivoCreateView.as_view(), name="create"),
    path("cultivos/<int:pk>/editar/", CultivoUpdateView.as_view(), name="update"),
    path("cultivos/<int:pk>/eliminar/", CultivoDeleteView.as_view(), name="delete"),
]
