from django.contrib import admin
from .models import Cultivo


@admin.register(Cultivo)
class CultivoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "tipo", "usuario", "fecha_siembra", "creado")
    list_filter = ("tipo", "fecha_siembra")
    search_fields = ("nombre", "usuario__username")
