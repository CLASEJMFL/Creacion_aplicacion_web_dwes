from .models import Notificacion, Usuario
from django import forms


class NotificacionForm(forms.ModelForm):
    class Meta:
        model = Notificacion
        fields = ["tipo", "mensaje", "usuario", "leida"]
        widgets = {
            "tipo": forms.Select(attrs={"class": "form-select"}),
            "mensaje": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Escribe el mensaje de la notificación"
            }),
            "usuario": forms.Select(attrs={"class": "form-select"}),
            "leida": forms.CheckboxInput(attrs={"class": "form-check-input"}),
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
        choices=[("", "Todos los tipos")] + list(Notificacion.TIPO_CHOICES),
        widget=forms.Select(attrs={"class": "form-select"})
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
        widget=forms.Select(attrs={"class": "form-select"})
    )