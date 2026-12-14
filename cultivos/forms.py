from django import forms
from .models import Cultivo


class CultivoForm(forms.ModelForm):
    class Meta:
        model = Cultivo
        fields = ["nombre", "tipo", "fecha_siembra", "observaciones"]
        widgets = {
            "fecha_siembra": forms.DateInput(attrs={"type": "date"}),
            "observaciones": forms.Textarea(attrs={"rows": 3}),
        }
