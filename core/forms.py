
from django import forms
from .models import (
    Juego,
    Grupo,
    Noticia,
    Usuario,
    Comentario,
    Amistad,
    Notificacion,
)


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


# ==========================================
# FORMULARIOS DE JUEGOS
# ==========================================

class JuegoForm(forms.ModelForm):
    genero = forms.ChoiceField(
        choices=[("", "Selecciona un género")] + GENEROS,
        widget=forms.Select(attrs={"class": "form-control"})
    )

    class Meta:
        model = Juego
        fields = [
            "nombre", "descripcion", "genero",
            "imagen", "fecha_lanzamiento", "plataformas"
        ]
        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del videojuego"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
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
        if genero not in [valor for valor, etiqueta in GENEROS]:
            raise forms.ValidationError("Debes seleccionar un género válido.")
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
        widget=forms.Select(attrs={"class": "form-control"})
    )
    fecha_lanzamiento = forms.DateField(
        required=False,
        label="Fecha de lanzamiento",
        widget=forms.DateInput(attrs={
            "class": "form-control",
            "type": "date"
        })
    )


# ==========================================
# FORMULARIOS DE GRUPOS
# ==========================================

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
                "rows": 4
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
        widget=forms.TextInput(attrs={"class": "form-control"})
    )
    descripcion = forms.CharField(
        required=False,
        label="Descripción",
        widget=forms.TextInput(attrs={"class": "form-control"})
    )
    fecha_creacion = forms.DateField(
        required=False,
        label="Fecha de creación",
        widget=forms.DateInput(attrs={
            "class": "form-control",
            "type": "date"
        })
    )


# ==========================================
# FORMULARIOS DE NOTICIAS
# ==========================================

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
            "autor": forms.Select(attrs={"class": "form-select"}),
            "grupo": forms.Select(attrs={"class": "form-select"}),
            "juego": forms.Select(attrs={"class": "form-select"}),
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
        queryset=Usuario.objects.order_by("username"),
        required=False,
        label="Autor",
        empty_label="Todos los autores",
        widget=forms.Select(attrs={"class": "form-select"})
    )
    juego = forms.ModelChoiceField(
        queryset=Juego.objects.order_by("nombre"),
        required=False,
        label="Juego",
        empty_label="Todos los juegos",
        widget=forms.Select(attrs={"class": "form-select"})
    )


# ==========================================
# FORMULARIOS DE COMENTARIOS
# ==========================================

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


# ==========================================
# FORMULARIOS DE AMISTADES
# ==========================================

class AmistadForm(forms.ModelForm):
    estado = forms.ChoiceField(
        choices=[
            ("pendiente", "Pendiente"),
            ("aceptada", "Aceptada"),
            ("rechazada", "Rechazada"),
        ],
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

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
        }

    def clean(self):
        cleaned_data = super().clean()
        origen = cleaned_data.get("usuario_origen")
        destino = cleaned_data.get("usuario_destino")

        if origen and destino and origen == destino:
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


# ==========================================
# FORMULARIOS DE NOTIFICACIONES
# ==========================================

class NotificacionForm(forms.ModelForm):
    class Meta:
        model = Notificacion
        fields = ["tipo", "mensaje", "usuario", "leida"]
        widgets = {
            "tipo": forms.Select(attrs={
                "class": "form-select"
            }),
            "mensaje": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Escribe el mensaje de la notificación"
            }),
            "usuario": forms.Select(attrs={
                "class": "form-select"
            }),
            "leida": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            }),
        }

    def clean_mensaje(self):
        mensaje = self.cleaned_data.get("mensaje", "").strip()

        if len(mensaje) < 5:
            raise forms.ValidationError(
                "El mensaje debe tener al menos 5 caracteres."
            )

        if len(mensaje) > 500:
            raise forms.ValidationError(
                "El mensaje no puede superar los 500 caracteres."
            )

        return mensaje


class NotificacionBusquedaForm(forms.Form):
    tipo = forms.ChoiceField(
        required=False,
        label="Tipo",
        choices=[
            ("", "Todos los tipos"),
            *Notificacion.TIPO_CHOICES,
        ],
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    mensaje = forms.CharField(
        required=False,
        label="Mensaje",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Buscar en el mensaje"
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
