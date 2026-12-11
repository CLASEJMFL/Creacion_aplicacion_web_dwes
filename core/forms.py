
from django import forms
from .models import Noticia


class NoticiaForm(forms.ModelForm):

    class Meta:
        model = Noticia
        fields = ["titulo", "contenido", "autor", "grupo", "juego"]

        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Título de la noticia"
            }),
            "contenido": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Escribe el contenido de la noticia"
            }),
            "autor": forms.Select(attrs={
                "class": "form-select"
            }),
            "grupo": forms.Select(attrs={
                "class": "form-select"
            }),
            "juego": forms.Select(attrs={
                "class": "form-select"
            }),
        }

    def clean_titulo(self):
        titulo = self.cleaned_data.get("titulo", "").strip()

        if len(titulo) < 5:
            raise forms.ValidationError(
                "El título debe tener al menos 5 caracteres."
            )

        return titulo

    def clean_contenido(self):
        contenido = self.cleaned_data.get("contenido", "").strip()

        if len(contenido) < 20:
            raise forms.ValidationError(
                "El contenido debe tener al menos 20 caracteres."
            )

        return contenido


class NoticiaBusquedaForm(forms.Form):

    titulo = forms.CharField(
        required=False,
        label="Título",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Buscar por título"
        })
    )

    autor = forms.ModelChoiceField(
        queryset=None,
        required=False,
        label="Autor",
        empty_label="Todos los autores",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    juego = forms.ModelChoiceField(
        queryset=None,
        required=False,
        label="Juego",
        empty_label="Todos los juegos",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        from .models import Usuario, Juego

        self.fields["autor"].queryset = Usuario.objects.order_by("username")
        self.fields["juego"].queryset = Juego.objects.order_by("nombre")
