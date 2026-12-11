
# ==========================================
# FORMULARIOS DE AMISTADES
# ==========================================

from .models import Amistad, Usuario
from django import forms

class AmistadForm(forms.ModelForm):
    class Meta:
        model = Amistad
        fields = [
            "usuario_origen",
            "usuario_destino",
            "estado",
        ]

        widgets = {
            "usuario_origen": forms.Select(attrs={
                "class": "form-select"
            }),
            "usuario_destino": forms.Select(attrs={
                "class": "form-select"
            }),
            "estado": forms.Select(attrs={
                "class": "form-select"
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        origen = cleaned_data.get("usuario_origen")
        destino = cleaned_data.get("usuario_destino")

        if origen and destino:
            if origen == destino:
                raise forms.ValidationError(
                    "Un usuario no puede enviarse una solicitud de amistad a sí mismo."
                )

        return cleaned_data


class AmistadBusquedaForm(forms.Form):
    usuario_origen = forms.ModelChoiceField(
        queryset=Usuario.objects.order_by("username"),
        required=False,
        label="Usuario de origen",
        empty_label="Todos los usuarios",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    usuario_destino = forms.ModelChoiceField(
        queryset=Usuario.objects.order_by("username"),
        required=False,
        label="Usuario de destino",
        empty_label="Todos los usuarios",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    estado = forms.ChoiceField(
        choices=[
    ("", "Todos los estados"),
    ("pendiente", "Pendiente"),
    ("aceptada", "Aceptada"),
    ("rechazada", "Rechazada"),
],
        required=False,
        label="Estado",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )
