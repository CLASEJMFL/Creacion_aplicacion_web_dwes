from django import forms
from .models import Grupo

class GrupoForm(forms.ModelForm):

    class Meta:
        model = Grupo
        fields = ["nombre", "descripcion", "imagen", "juegos"]
        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del grupo"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Describe el grupo"
            }),
            "imagen": forms.URLInput(attrs={
                "class": "form-control",
                "placeholder": "https://ejemplo.com/imagen.jpg"
            }),
            "juegos": forms.CheckboxSelectMultiple(),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get("nombre", "").strip()

        if len(nombre) < 3:
            raise forms.ValidationError(
                "El nombre del grupo debe tener al menos 3 caracteres."
            )

        return nombre


class GrupoBusquedaForm(forms.Form):

    nombre = forms.CharField(
        required=False,
        label="Nombre del grupo",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Buscar por nombre"
        })
    )

    descripcion = forms.CharField(
        required=False,
        label="Descripción",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Buscar en la descripción"
        })
    )

    fecha_creacion = forms.DateField(
        required=False,
        label="Fecha de creación",
        widget=forms.DateInput(attrs={
            "class": "form-control",
            "type": "date"
        })
    )
