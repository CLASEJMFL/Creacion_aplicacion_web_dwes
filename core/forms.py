
from django import forms
from .models import Juego, Grupo


GENEROS = [
    ("Acción", "Acción"),
    ("Aventura", "Aventura"),
    ("Deportes", "Deportes"),
    ("Estrategia", "Estrategia"),
    ("Rol", "Rol"),
    ("Shooter", "Shooter"),
    ("Simulación", "Simulación"),
    ("Otros", "Otros"),
]


# =========================
# FORMULARIO DE JUEGOS
# =========================

class JuegoForm(forms.ModelForm):

    genero = forms.ChoiceField(
        choices=[("", "Selecciona un género")] + GENEROS,
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    class Meta:
        model = Juego
        fields = [
            "nombre",
            "descripcion",
            "genero",
            "imagen",
            "fecha_lanzamiento",
            "plataformas",
        ]

        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del videojuego"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Descripción del videojuego"
            }),
            "imagen": forms.URLInput(attrs={
                "class": "form-control",
                "placeholder": "https://ejemplo.com/imagen.jpg"
            }),
            "fecha_lanzamiento": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "plataformas": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "PC, PlayStation, Xbox..."
            }),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get("nombre", "").strip()

        if len(nombre) < 3:
            raise forms.ValidationError(
                "El nombre debe tener al menos 3 caracteres."
            )

        return nombre

    def clean_genero(self):
        genero = self.cleaned_data.get("genero")
        generos_validos = [valor for valor, etiqueta in GENEROS]

        if genero not in generos_validos:
            raise forms.ValidationError(
                "Debes seleccionar un género válido."
            )

        return genero


class JuegoBusquedaForm(forms.Form):

    nombre = forms.CharField(
        required=False,
        label="Nombre del juego",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Buscar por nombre"
        })
    )

    genero = forms.ChoiceField(
        required=False,
        label="Género",
        choices=[("", "Todos los géneros")] + GENEROS,
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    fecha_lanzamiento = forms.DateField(
        required=False,
        label="Fecha de lanzamiento",
        widget=forms.DateInput(attrs={
            "class": "form-control",
            "type": "date"
        })
    )


# =========================
# FORMULARIO DE GRUPOS
# =========================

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
