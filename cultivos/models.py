from django.conf import settings
from django.db import models


class Cultivo(models.Model):
    TIPOS = [
        ("Hortaliza", "Hortaliza"),
        ("Fruta", "Fruta"),
        ("Hierba aromática", "Hierba aromática"),
        ("Legumbre", "Legumbre"),
        ("Otro", "Otro"),
    ]

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="cultivos",
    )
    nombre = models.CharField("Nombre del cultivo", max_length=100)
    tipo = models.CharField("Tipo", max_length=30, choices=TIPOS)
    fecha_siembra = models.DateField("Fecha de siembra")
    observaciones = models.TextField("Observaciones", blank=True)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado"]
        verbose_name = "cultivo"
        verbose_name_plural = "cultivos"

    def __str__(self):
        return f"{self.nombre} ({self.usuario.username})"
