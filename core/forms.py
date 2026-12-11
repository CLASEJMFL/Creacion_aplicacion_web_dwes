
# ==========================================
# FORMULARIOS DE COMENTARIOS
# ==========================================

from .models import Comentario, Usuario, Noticia
from django import forms

class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ["contenido", "usuario", "noticia"]
        widgets = {
            "contenido": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Escribe tu comentario..."
            }),
            "usuario": forms.Select(attrs={
                "class": "form-select"
            }),
            "noticia": forms.Select(attrs={
                "class": "form-select"
            }),
        }

    def clean_contenido(self):
        contenido = self.cleaned_data.get("contenido", "").strip()

        if len(contenido) < 3:
            raise forms.ValidationError(
                "El comentario debe tener al menos 3 caracteres."
            )

        if len(contenido) > 1000:
            raise forms.ValidationError(
                "El comentario no puede superar los 1000 caracteres."
            )

        return contenido


class ComentarioBusquedaForm(forms.Form):
    contenido = forms.CharField(
        required=False,
        label="Contenido",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Buscar por contenido"
        })
    )

    usuario = forms.ModelChoiceField(
        queryset=Usuario.objects.order_by("username"),
        required=False,
        label="Usuario",
        empty_label="Todos los usuarios",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    noticia = forms.ModelChoiceField(
        queryset=Noticia.objects.order_by("titulo"),
        required=False,
        label="Noticia",
        empty_label="Todas las noticias",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )
